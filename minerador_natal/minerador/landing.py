"""Busca leve das landing pages (httpx, sem navegador) para procurar sinais de estoque no Brasil."""
from __future__ import annotations

import asyncio
import html as html_lib
import logging
import random
import re
from urllib.parse import urlparse

from .config import Config
from .navegador import user_agent_aleatorio

log = logging.getLogger(__name__)

_RX_SCRIPT = re.compile(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", re.S | re.I)
_RX_TAG = re.compile(r"<[^>]+>")
_RX_ESPACO = re.compile(r"\s+")
_DOMINIOS_IGNORADOS = ("facebook.com", "instagram.com", "fb.me", "whatsapp.com", "wa.me", "m.me")


def html_para_texto(html: str, limite: int = 60_000) -> str:
    t = _RX_SCRIPT.sub(" ", html or "")
    t = _RX_TAG.sub(" ", t)
    t = html_lib.unescape(t)
    return _RX_ESPACO.sub(" ", t).strip()[:limite]


def url_valida(url: str) -> bool:
    try:
        p = urlparse(url)
    except Exception:
        return False
    if p.scheme not in ("http", "https") or not p.netloc:
        return False
    return not any(p.netloc.endswith(d) for d in _DOMINIOS_IGNORADOS)


async def buscar_textos(urls: list[str], cfg: Config, concorrencia: int = 4) -> dict[str, str]:
    """Retorna {url: texto_visível}. Falhas viram string vazia (nunca lança)."""
    try:
        import httpx
    except ImportError:
        log.warning("httpx não instalado: verificação de landing page desativada")
        return {}

    unicas = [u for u in dict.fromkeys(urls) if url_valida(u)][: cfg.landing_max]
    resultado: dict[str, str] = {}
    sem = asyncio.Semaphore(concorrencia)

    async with httpx.AsyncClient(
        follow_redirects=True,
        timeout=cfg.landing_timeout,
        headers={"Accept-Language": "pt-BR,pt;q=0.9"},
    ) as cliente:
        async def um(url: str):
            async with sem:
                await asyncio.sleep(random.uniform(0.3, 1.2))
                try:
                    r = await cliente.get(url, headers={"User-Agent": user_agent_aleatorio()})
                    tipo = r.headers.get("content-type", "")
                    resultado[url] = html_para_texto(r.text) if r.status_code < 400 and "html" in tipo else ""
                except Exception as e:
                    log.debug("Landing %s falhou: %s", url, e)
                    resultado[url] = ""

        await asyncio.gather(*(um(u) for u in unicas))
    ok = sum(1 for v in resultado.values() if v)
    log.info("Landing pages: %d/%d lidas", ok, len(unicas))
    return resultado
