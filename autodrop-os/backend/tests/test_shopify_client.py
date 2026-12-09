import asyncio
import json

import httpx
import pytest

from app.services.shopify import (
    ShopifyAPIError, ShopifyAuthError, ShopifyClient, ShopifyConfigError, ShopifyUserError,
)

SHOP = "loja-teste.myshopify.com"
SHOP_DATA = {
    "data": {
        "shop": {
            "name": "Loja Teste", "email": "x@y.com", "myshopifyDomain": SHOP,
            "currencyCode": "BRL", "ianaTimezone": "America/Sao_Paulo",
            "plan": {"displayName": "Basic"}, "primaryDomain": {"url": "https://loja.com.br"},
        },
        "currentAppInstallation": {"accessScopes": [
            {"handle": h} for h in ["write_products", "write_inventory", "read_locations", "read_orders"]
        ]},
    },
    "extensions": {"cost": {"actualQueryCost": 2, "throttleStatus": {
        "maximumAvailable": 2000, "currentlyAvailable": 1998, "restoreRate": 100}}},
}


def run(coro):
    return asyncio.run(coro)


@pytest.fixture(autouse=True)
def fast_sleep(monkeypatch):
    async def _noop(_):
        return None
    monkeypatch.setattr(asyncio, "sleep", _noop)


def make_client(handler, **kw):
    kw.setdefault("access_token", "shpat_test")
    return ShopifyClient(SHOP, api_version="2026-10", transport=httpx.MockTransport(handler), **kw)


def test_requires_credentials():
    with pytest.raises(ShopifyConfigError):
        ShopifyClient(SHOP)
    with pytest.raises(ShopifyConfigError):
        ShopifyClient("", access_token="x")


def test_static_token_connection_and_missing_scopes():
    seen = {}

    def handler(req: httpx.Request):
        seen["url"] = str(req.url)
        seen["token"] = req.headers.get("X-Shopify-Access-Token")
        return httpx.Response(200, json=SHOP_DATA)

    async def go():
        async with make_client(handler) as c:
            return await c.test_connection()

    info = run(go())
    assert seen["url"] == f"https://{SHOP}/admin/api/2026-10/graphql.json"
    assert seen["token"] == "shpat_test"
    assert info.name == "Loja Teste" and info.currency == "BRL"
    assert "read_products" not in info.missing_scopes  # implícito por write_products
    assert "write_merchant_managed_fulfillment_orders" in info.missing_scopes


def test_client_credentials_fetch_and_refresh_on_401():
    calls = {"token": 0, "gql": 0}

    def handler(req: httpx.Request):
        if req.url.path == "/admin/oauth/access_token":
            calls["token"] += 1
            body = dict(x.split("=") for x in req.content.decode().split("&"))
            assert body["grant_type"] == "client_credentials"
            return httpx.Response(200, json={"access_token": f"tok{calls['token']}", "expires_in": 86399})
        calls["gql"] += 1
        if req.headers["X-Shopify-Access-Token"] == "tok1":
            return httpx.Response(401, text="expired")
        return httpx.Response(200, json=SHOP_DATA)

    async def go():
        async with make_client(handler, access_token=None, client_id="id", client_secret="sec") as c:
            return await c.test_connection()

    info = run(go())
    assert info.domain == SHOP
    assert calls == {"token": 2, "gql": 2}


def test_bad_client_credentials():
    def handler(req):
        return httpx.Response(400, json={"error": "invalid_client"})

    async def go():
        async with make_client(handler, access_token=None, client_id="id", client_secret="bad") as c:
            await c.test_connection()

    with pytest.raises(ShopifyAuthError):
        run(go())


def test_invalid_static_token_raises_auth_error():
    async def go():
        async with make_client(lambda r: httpx.Response(401, text="Invalid API key")) as c:
            await c.test_connection()

    with pytest.raises(ShopifyAuthError):
        run(go())


def test_retries_on_throttle_and_5xx():
    n = {"i": 0}

    def handler(req):
        n["i"] += 1
        if n["i"] == 1:
            return httpx.Response(503)
        if n["i"] == 2:
            return httpx.Response(200, json={
                "errors": [{"message": "Throttled", "extensions": {"code": "THROTTLED"}}],
                "extensions": {"cost": {"requestedQueryCost": 100, "throttleStatus": {
                    "currentlyAvailable": 10, "restoreRate": 100, "maximumAvailable": 2000}}},
            })
        return httpx.Response(200, json=SHOP_DATA)

    async def go():
        async with make_client(handler) as c:
            return await c.test_connection()

    assert run(go()).name == "Loja Teste"
    assert n["i"] == 3


def test_graphql_errors_and_user_errors():
    def handler(req):
        q = json.loads(req.content)["query"]
        if "broken" in q:
            return httpx.Response(200, json={"errors": [{"message": "Field 'x' doesn't exist"}]})
        return httpx.Response(200, json={"data": {"productUpdate": {
            "product": None, "userErrors": [{"field": ["title"], "message": "can't be blank"}]}}})

    async def go_err():
        async with make_client(handler) as c:
            await c.graphql("query broken { x }")

    async def go_user():
        async with make_client(handler) as c:
            await c.mutate("mutation { productUpdate }", {}, "productUpdate")

    with pytest.raises(ShopifyAPIError, match="doesn't exist"):
        run(go_err())
    with pytest.raises(ShopifyUserError, match="title: can't be blank"):
        run(go_user())
