"""Fábrica do navegador Playwright com boas práticas de acesso educado.

- User-Agent rotativo (Chrome/Edge de desktop reais) e viewport variável.
- Locale pt-BR e fuso de São Paulo (coerente com country=BR).
- Atrasos aleatórios entre ações e rolagem "humana".
- Perfil persistente opcional (login manual uma vez reduz bloqueios).
- Toda navegação é protegida: timeout ou erro nunca derruba o pipeline.
"""
from __future__ import annotations

import asyncio
import logging
import random
from contextlib import asynccontextmanager
from typing import AsyncIterator

from .config import Config

log = logging.getLogger(__name__)

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
]

VIEWPORTS = [(1366, 768), (1440, 900), (1536, 864), (1600, 900), (1920, 1080)]


def user_agent_aleatorio() -> str:
    return random.choice(USER_AGENTS)


async def pausa(cfg: Config, fator: float = 1.0) -> None:
    """Atraso aleatório entre ATRASO_MIN e ATRASO_MAX (multiplicado por fator)."""
    lo, hi = sorted((cfg.atraso_min, cfg.atraso_max))
    await asyncio.sleep(random.uniform(lo, hi) * fator)


@asynccontextmanager
async def abrir_contexto(cfg: Config) -> AsyncIterator["object"]:
    """Abre um BrowserContext do Playwright e garante o fechamento."""
    from playwright.async_api import async_playwright

    largura, altura = random.choice(VIEWPORTS)
    opcoes = dict(
        user_agent=user_agent_aleatorio(),
        viewport={"width": largura, "height": altura},
        locale="pt-BR",
        timezone_id="America/Sao_Paulo",
        extra_http_headers={"Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.7,en;q=0.6"},
    )
    lancamento = {"headless": cfg.headless}
    if cfg.executavel_chromium:
        lancamento["executable_path"] = cfg.executavel_chromium
    async with async_playwright() as pw:
        navegador = None
        if cfg.perfil_navegador:
            contexto = await pw.chromium.launch_persistent_context(
                cfg.perfil_navegador, **lancamento, **opcoes
            )
        else:
            navegador = await pw.chromium.launch(**lancamento)
            contexto = await navegador.new_context(**opcoes)
        contexto.set_default_timeout(cfg.timeout_ms)
        contexto.set_default_navigation_timeout(cfg.timeout_ms)
        try:
            yield contexto
        finally:
            try:
                await contexto.close()
            finally:
                if navegador:
                    await navegador.close()


async def ir_para(pagina, url: str, cfg: Config) -> bool:
    """Navega com tratamento de timeout. Retorna False em falha (sem lançar)."""
    try:
        await pagina.goto(url, wait_until="domcontentloaded", timeout=cfg.timeout_ms)
        try:
            await pagina.wait_for_load_state("networkidle", timeout=min(cfg.timeout_ms, 15000))
        except Exception:
            pass  # páginas com polling nunca ficam "idle": seguimos assim mesmo
        await pausa(cfg, 0.6)
        return True
    except Exception as e:  # TimeoutError, net::ERR_*, etc.
        log.warning("Falha ao abrir %s: %s", url, str(e).splitlines()[0])
        return False


async def fechar_popups(pagina) -> None:
    """Tenta fechar diálogos de cookies/login. Ignora silenciosamente se não existirem."""
    rotulos = [
        "Permitir todos os cookies", "Recusar cookies opcionais", "Allow all cookies",
        "Decline optional cookies", "Aceitar", "Accept all", "Fechar", "Close", "Agora não", "Not now",
    ]
    for r in rotulos:
        try:
            botao = pagina.get_by_role("button", name=r, exact=False).first
            if await botao.is_visible(timeout=600):
                await botao.click(timeout=1500)
                await asyncio.sleep(0.4)
        except Exception:
            continue


async def rolar(pagina, cfg: Config, vezes: int, condicao_parada=None) -> None:
    """Rola a página em passos variáveis para disparar o carregamento infinito."""
    sem_progresso = 0
    altura_antes = 0
    for i in range(vezes):
        try:
            await pagina.mouse.wheel(0, random.randint(1400, 2600))
            await pausa(cfg, 0.5)
            altura = await pagina.evaluate("document.body ? document.body.scrollHeight : 0")
        except Exception as e:
            log.debug("Rolagem interrompida: %s", e)
            return
        if condicao_parada and condicao_parada():
            log.debug("Condição de parada atingida após %d rolagens", i + 1)
            return
        sem_progresso = sem_progresso + 1 if altura <= altura_antes else 0
        altura_antes = altura
        if sem_progresso >= 3:
            log.debug("Fim do conteúdo após %d rolagens", i + 1)
            return
