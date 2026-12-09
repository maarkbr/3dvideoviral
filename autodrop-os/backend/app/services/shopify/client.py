"""Cliente assíncrono para a Shopify Admin GraphQL API.

Autenticação (em ordem de prioridade):
  A) SHOPIFY_ACCESS_TOKEN: token fixo (shpat_...) de app personalizado.
  B) SHOPIFY_CLIENT_ID + SHOPIFY_CLIENT_SECRET: client credentials grant
     (apps do Dev Dashboard). O token expira e é renovado automaticamente.

Inclui retry com backoff para 429/5xx e para o erro THROTTLED do GraphQL
(limite por custo de query), respeitando o throttleStatus devolvido pela API.
"""
from __future__ import annotations

import asyncio
import logging
import time
from dataclasses import dataclass, field
from typing import Any

import httpx

from app.core.config import Settings, get_settings
from app.services.shopify.errors import (
    ShopifyAPIError,
    ShopifyAuthError,
    ShopifyConfigError,
    ShopifyUserError,
)
from app.services.shopify.queries import REQUIRED_SCOPES, SHOP_INFO

log = logging.getLogger("autodrop.shopify")

RETRY_STATUS = {429, 500, 502, 503, 504}


@dataclass
class ShopInfo:
    name: str
    domain: str
    email: str | None
    currency: str
    timezone: str | None
    plan: str | None
    primary_url: str | None
    scopes: list[str] = field(default_factory=list)

    @property
    def missing_scopes(self) -> list[str]:
        granted = set(self.scopes)
        # write_X implica read_X na Shopify
        granted |= {s.replace("write_", "read_", 1) for s in self.scopes if s.startswith("write_")}
        return sorted(REQUIRED_SCOPES - granted)


class ShopifyClient:
    def __init__(
        self,
        shop: str,
        *,
        api_version: str = "2026-10",
        access_token: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        max_retries: int = 4,
        timeout: float = 30.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        if not shop:
            raise ShopifyConfigError("SHOPIFY_SHOP_URL não configurado.")
        if not access_token and not (client_id and client_secret):
            raise ShopifyConfigError(
                "Defina SHOPIFY_ACCESS_TOKEN ou SHOPIFY_CLIENT_ID + SHOPIFY_CLIENT_SECRET."
            )
        self.shop = shop
        self.api_version = api_version
        self._static_token = access_token or None
        self._client_id = client_id
        self._client_secret = client_secret
        self._token: str | None = self._static_token
        self._token_expires_at: float = float("inf") if self._static_token else 0.0
        self._token_lock = asyncio.Lock()
        self.max_retries = max_retries
        self._http = httpx.AsyncClient(
            base_url=f"https://{shop}",
            timeout=timeout,
            transport=transport,
            headers={"User-Agent": "AutoDropOS/0.1"},
        )

    # ------------------------------------------------------------------ setup
    @classmethod
    def from_settings(cls, settings: Settings | None = None, **kw: Any) -> "ShopifyClient":
        s = settings or get_settings()
        return cls(
            s.shopify_shop_url,
            api_version=s.shopify_api_version,
            access_token=s.shopify_access_token or None,
            client_id=s.shopify_client_id or None,
            client_secret=s.shopify_client_secret or None,
            **kw,
        )

    async def __aenter__(self) -> "ShopifyClient":
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self._http.aclose()

    @property
    def graphql_path(self) -> str:
        return f"/admin/api/{self.api_version}/graphql.json"

    # ------------------------------------------------------------------- auth
    async def _get_token(self, force_refresh: bool = False) -> str:
        if self._static_token:
            return self._static_token
        async with self._token_lock:
            if not force_refresh and self._token and time.monotonic() < self._token_expires_at:
                return self._token
            resp = await self._http.post(
                "/admin/oauth/access_token",
                data={
                    "grant_type": "client_credentials",
                    "client_id": self._client_id,
                    "client_secret": self._client_secret,
                },
            )
            if resp.status_code in (400, 401, 403):
                raise ShopifyAuthError(
                    f"Client credentials recusadas ({resp.status_code}): {resp.text[:300]}"
                )
            resp.raise_for_status()
            body = resp.json()
            self._token = body["access_token"]
            expires_in = int(body.get("expires_in") or 86399)
            self._token_expires_at = time.monotonic() + max(expires_in - 60, 30)
            log.info("Token Shopify renovado (expira em %ss)", expires_in)
            return self._token

    # ---------------------------------------------------------------- graphql
    async def graphql(self, query: str, variables: dict[str, Any] | None = None) -> dict[str, Any]:
        """Executa uma query/mutation e devolve `data`. Lança erro se vier `errors`."""
        payload = {"query": query, "variables": variables or {}}
        refreshed = False
        attempt = 0
        while True:
            token = await self._get_token()
            try:
                resp = await self._http.post(
                    self.graphql_path,
                    json=payload,
                    headers={"X-Shopify-Access-Token": token},
                )
            except httpx.TransportError as e:
                if attempt >= self.max_retries:
                    raise ShopifyAPIError(f"Falha de rede ao falar com a Shopify: {e}") from e
                await self._sleep_backoff(attempt)
                attempt += 1
                continue

            if resp.status_code == 401 and not self._static_token and not refreshed:
                await self._get_token(force_refresh=True)
                refreshed = True
                continue
            if resp.status_code in (401, 403):
                raise ShopifyAuthError(
                    f"Shopify recusou o acesso ({resp.status_code}). Verifique token e escopos. "
                    f"Resposta: {resp.text[:300]}"
                )
            if resp.status_code == 404:
                raise ShopifyAPIError(
                    f"Endpoint não encontrado: confira SHOPIFY_SHOP_URL ({self.shop}) e "
                    f"SHOPIFY_API_VERSION ({self.api_version}).",
                    status_code=404,
                )
            if resp.status_code in RETRY_STATUS:
                if attempt >= self.max_retries:
                    raise ShopifyAPIError(
                        f"Shopify indisponível após {attempt + 1} tentativas ({resp.status_code}).",
                        status_code=resp.status_code,
                    )
                retry_after = resp.headers.get("Retry-After")
                await self._sleep_backoff(attempt, float(retry_after) if retry_after else None)
                attempt += 1
                continue
            if resp.is_error:
                raise ShopifyAPIError(
                    f"Erro HTTP {resp.status_code}: {resp.text[:300]}", status_code=resp.status_code
                )

            body = resp.json()
            errors = body.get("errors")
            if errors:
                if self._is_throttled(errors) and attempt < self.max_retries:
                    await asyncio.sleep(self._throttle_wait(body))
                    attempt += 1
                    continue
                raise ShopifyAPIError(_format_errors(errors), errors=errors)

            self._log_cost(body)
            return body.get("data") or {}

    async def mutate(self, query: str, variables: dict[str, Any], root: str) -> dict[str, Any]:
        """Executa uma mutation e lança ShopifyUserError se `root.userErrors` vier preenchido."""
        data = await self.graphql(query, variables)
        result = data.get(root) or {}
        user_errors = result.get("userErrors") or []
        if user_errors:
            raise ShopifyUserError(user_errors)
        return result

    # ---------------------------------------------------------------- helpers
    async def test_connection(self) -> ShopInfo:
        data = await self.graphql(SHOP_INFO)
        shop = data["shop"]
        scopes = [s["handle"] for s in (data.get("currentAppInstallation") or {}).get("accessScopes", [])]
        return ShopInfo(
            name=shop["name"],
            domain=shop["myshopifyDomain"],
            email=shop.get("email"),
            currency=shop["currencyCode"],
            timezone=shop.get("ianaTimezone"),
            plan=(shop.get("plan") or {}).get("displayName"),
            primary_url=(shop.get("primaryDomain") or {}).get("url"),
            scopes=sorted(scopes),
        )

    @staticmethod
    def _is_throttled(errors: list[dict]) -> bool:
        return any((e.get("extensions") or {}).get("code") == "THROTTLED" for e in errors)

    @staticmethod
    def _throttle_wait(body: dict) -> float:
        cost = (body.get("extensions") or {}).get("cost") or {}
        status = cost.get("throttleStatus") or {}
        needed = float(cost.get("requestedQueryCost") or 50)
        available = float(status.get("currentlyAvailable") or 0)
        restore = float(status.get("restoreRate") or 50)
        return min(max((needed - available) / restore, 0.5), 10.0)

    @staticmethod
    def _log_cost(body: dict) -> None:
        cost = (body.get("extensions") or {}).get("cost")
        if cost:
            ts = cost.get("throttleStatus") or {}
            log.debug(
                "GraphQL custo=%s disponível=%s/%s",
                cost.get("actualQueryCost"), ts.get("currentlyAvailable"), ts.get("maximumAvailable"),
            )

    @staticmethod
    async def _sleep_backoff(attempt: int, retry_after: float | None = None) -> None:
        await asyncio.sleep(retry_after if retry_after is not None else min(0.5 * 2**attempt, 8.0))


def _format_errors(errors: list[dict] | str) -> str:
    if isinstance(errors, str):
        return errors
    return "; ".join(str(e.get("message", e)) for e in errors)
