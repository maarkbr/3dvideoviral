"""Configuração lida do .env (com valores padrão seguros)."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # python-dotenv é opcional para os testes
    load_dotenv = None

RAIZ = Path(__file__).resolve().parent.parent


def _bool(nome: str, padrao: bool) -> bool:
    v = os.getenv(nome)
    if v is None or v.strip() == "":
        return padrao
    return v.strip().lower() in ("1", "true", "sim", "yes", "on")


def _int(nome: str, padrao: int) -> int:
    try:
        return int(os.getenv(nome, "").strip() or padrao)
    except ValueError:
        return padrao


def _float(nome: str, padrao: float) -> float:
    try:
        return float(os.getenv(nome, "").strip() or padrao)
    except ValueError:
        return padrao


def _lista(nome: str, padrao: list[str]) -> list[str]:
    v = os.getenv(nome)
    if not v or not v.strip():
        return padrao
    return [x.strip() for x in v.split(",") if x.strip()]


@dataclass
class Config:
    headless: bool = True
    perfil_navegador: str = ""
    executavel_chromium: str = ""
    atraso_min: float = 2.0
    atraso_max: float = 5.0
    timeout_ms: int = 45000

    meta_palavras: list[str] = field(default_factory=lambda: [
        "presente de natal", "natal 2026", "envio imediato", "estoque no brasil", "frete grátis",
    ])
    meta_max_por_palavra: int = 120
    meta_rolagens_max: int = 15
    meta_dias_minimos: int = 7

    tiktok_hashtags: list[str] = field(default_factory=lambda: [
        "natal", "presentedenatal", "achadinhosdenatal", "tiktokmademebuyit",
    ])
    tiktok_periodo: int = 7
    tiktok_max_videos: int = 60

    verificar_landing: bool = True
    landing_max: int = 60
    landing_timeout: float = 12.0

    usar_llm: bool = False
    llm_modelo: str = "claude-opus-5-5"
    llm_max_itens: int = 25

    pasta_saida: Path = RAIZ / "saida"

    @classmethod
    def carregar(cls) -> "Config":
        if load_dotenv:
            load_dotenv(RAIZ / ".env")
        padrao = cls()
        pasta = os.getenv("PASTA_SAIDA", "").strip()
        return cls(
            headless=_bool("HEADLESS", padrao.headless),
            perfil_navegador=os.getenv("PERFIL_NAVEGADOR", "").strip(),
            executavel_chromium=os.getenv("CHROMIUM_EXECUTAVEL", "").strip(),
            atraso_min=_float("ATRASO_MIN", padrao.atraso_min),
            atraso_max=_float("ATRASO_MAX", padrao.atraso_max),
            timeout_ms=_int("TIMEOUT_MS", padrao.timeout_ms),
            meta_palavras=_lista("META_PALAVRAS", padrao.meta_palavras),
            meta_max_por_palavra=_int("META_MAX_ANUNCIOS_POR_PALAVRA", padrao.meta_max_por_palavra),
            meta_rolagens_max=_int("META_ROLAGENS_MAX", padrao.meta_rolagens_max),
            meta_dias_minimos=_int("META_DIAS_MINIMOS_ATIVO", padrao.meta_dias_minimos),
            tiktok_hashtags=[h.lstrip("#") for h in _lista("TIKTOK_HASHTAGS", padrao.tiktok_hashtags)],
            tiktok_periodo=_int("TIKTOK_PERIODO", padrao.tiktok_periodo),
            tiktok_max_videos=_int("TIKTOK_MAX_VIDEOS_POR_HASHTAG", padrao.tiktok_max_videos),
            verificar_landing=_bool("VERIFICAR_LANDING", padrao.verificar_landing),
            landing_max=_int("LANDING_MAX", padrao.landing_max),
            landing_timeout=_float("LANDING_TIMEOUT", padrao.landing_timeout),
            usar_llm=_bool("USAR_LLM", padrao.usar_llm),
            llm_modelo=os.getenv("LLM_MODELO", "").strip() or padrao.llm_modelo,
            llm_max_itens=_int("LLM_MAX_ITENS", padrao.llm_max_itens),
            pasta_saida=(RAIZ / pasta) if pasta and not os.path.isabs(pasta) else Path(pasta or padrao.pasta_saida),
        )
