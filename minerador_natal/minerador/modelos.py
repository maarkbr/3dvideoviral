"""Estruturas de dados do pipeline."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class AnuncioMeta:
    ad_id: str
    pagina: str
    copy: str = ""
    titulo: str = ""
    link_destino: str = ""
    data_inicio: datetime | None = None
    ativo: bool = True
    anuncios_semelhantes: int = 1  # "X anúncios usam este criativo e texto" (collation_count)
    plataformas: list[str] = field(default_factory=list)
    palavra_busca: str = ""
    origem: str = "graphql"  # graphql | html | dom | demo

    @property
    def dias_ativo(self) -> int | None:
        if not self.data_inicio:
            return None
        return max(0, (datetime.now(timezone.utc) - self.data_inicio).days)

    @property
    def url_biblioteca(self) -> str:
        return f"https://www.facebook.com/ads/library/?id={self.ad_id}"


@dataclass
class VideoTikTok:
    video_id: str
    descricao: str = ""
    autor: str = ""
    visualizacoes: int = 0
    curtidas: int = 0
    comentarios: int = 0
    compartilhamentos: int = 0
    hashtag_origem: str = ""
    link: str = ""

    @property
    def engajamento(self) -> float:
        if not self.visualizacoes:
            return 0.0
        return (self.curtidas + self.comentarios + self.compartilhamentos) / self.visualizacoes


@dataclass
class HashtagTikTok:
    nome: str
    publicacoes: int = 0
    visualizacoes: int = 0
    ranking: int | None = None
    origem: str = ""


@dataclass
class ProdutoAvaliado:
    anuncio: AnuncioMeta
    produto_chave: str = ""
    anuncios_mesmo_produto: int = 1
    anuncios_mesma_pagina: int = 1
    texto_landing: str = ""
    score_estoque: float = 0.0
    score_escala: float = 0.0
    score_natal: float = 0.0
    score_tiktok: float = 0.0
    score_llm: float | None = None
    produto_llm: str = ""
    justificativa_llm: str = ""
    termos_estoque: list[str] = field(default_factory=list)
    termos_negativos: list[str] = field(default_factory=list)
    termos_natal: list[str] = field(default_factory=list)
    termos_tiktok: list[str] = field(default_factory=list)
    score_validacao: float = 0.0
