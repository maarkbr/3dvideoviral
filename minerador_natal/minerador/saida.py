"""Gravação dos CSVs e relatório no terminal."""
from __future__ import annotations

import csv
from pathlib import Path

from .modelos import HashtagTikTok, ProdutoAvaliado, VideoTikTok

COLUNAS = [
    "rank", "score_validacao", "score_estoque", "score_escala", "score_natal", "score_tiktok", "score_llm",
    "produto_llm", "pagina", "titulo", "copy", "link_destino", "data_inicio", "dias_ativo",
    "anuncios_semelhantes", "anuncios_mesmo_produto", "anuncios_mesma_pagina",
    "termos_estoque", "termos_importacao", "termos_natal", "termos_tiktok",
    "palavra_busca", "produto_chave", "ad_id", "url_biblioteca", "justificativa_llm", "origem",
]


def _linha(rank: int, p: ProdutoAvaliado) -> dict:
    a = p.anuncio
    return {
        "rank": rank,
        "score_validacao": p.score_validacao,
        "score_estoque": round(p.score_estoque, 1),
        "score_escala": round(p.score_escala, 1),
        "score_natal": round(p.score_natal, 1),
        "score_tiktok": round(p.score_tiktok, 1),
        "score_llm": "" if p.score_llm is None else p.score_llm,
        "produto_llm": p.produto_llm,
        "pagina": a.pagina,
        "titulo": a.titulo,
        "copy": " ".join(a.copy.split())[:500],
        "link_destino": a.link_destino,
        "data_inicio": a.data_inicio.date().isoformat() if a.data_inicio else "",
        "dias_ativo": a.dias_ativo if a.dias_ativo is not None else "",
        "anuncios_semelhantes": a.anuncios_semelhantes,
        "anuncios_mesmo_produto": p.anuncios_mesmo_produto,
        "anuncios_mesma_pagina": p.anuncios_mesma_pagina,
        "termos_estoque": "; ".join(p.termos_estoque),
        "termos_importacao": "; ".join(p.termos_negativos),
        "termos_natal": "; ".join(p.termos_natal),
        "termos_tiktok": "; ".join(p.termos_tiktok),
        "palavra_busca": a.palavra_busca,
        "produto_chave": p.produto_chave,
        "ad_id": a.ad_id,
        "url_biblioteca": a.url_biblioteca,
        "justificativa_llm": p.justificativa_llm,
        "origem": a.origem,
    }


def salvar_produtos(itens: list[ProdutoAvaliado], pasta: Path) -> Path:
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / "produtos_minerados_natal.csv"
    # utf-8-sig: abre com acentos corretos no Excel; ';' é o separador do Excel em pt-BR
    with arq.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS, delimiter=";")
        w.writeheader()
        for i, p in enumerate(itens, 1):
            w.writerow(_linha(i, p))
    return arq


def salvar_tiktok(hashtags: list[HashtagTikTok], videos: list[VideoTikTok], pasta: Path) -> Path:
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / "tiktok_tendencias_natal.csv"
    with arq.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["tipo", "nome_ou_descricao", "autor", "visualizacoes", "curtidas", "comentarios",
                    "compartilhamentos", "engajamento_%", "publicacoes", "ranking", "origem", "link"])
        for h in sorted(hashtags, key=lambda x: x.visualizacoes, reverse=True):
            w.writerow(["hashtag", f"#{h.nome}", "", h.visualizacoes, "", "", "", "", h.publicacoes,
                        h.ranking or "", h.origem, f"https://www.tiktok.com/tag/{h.nome}"])
        for v in sorted(videos, key=lambda x: x.visualizacoes, reverse=True):
            w.writerow(["video", " ".join(v.descricao.split())[:300], v.autor, v.visualizacoes, v.curtidas,
                        v.comentarios, v.compartilhamentos, round(v.engajamento * 100, 2), "", "",
                        v.hashtag_origem, v.link])
    return arq


def _fmt(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)


def relatorio(
    itens: list[ProdutoAvaliado],
    total_coletado: int,
    total_filtrado: int,
    hashtags: list[HashtagTikTok],
    videos: list[VideoTikTok],
    termos_tiktok: dict[str, float],
    top: int = 15,
) -> str:
    L = []
    barra = "=" * 100
    L.append(barra)
    L.append("  MINERADOR DE PRODUTOS DE NATAL: RELATÓRIO")
    L.append(barra)
    L.append(f"  Anúncios coletados na Meta Ad Library : {total_coletado}")
    L.append(f"  Ativos há 7+ dias (após filtro)       : {total_filtrado}")
    L.append(f"  Produtos únicos avaliados             : {len(itens)}")
    L.append(f"  Hashtags / vídeos TikTok              : {len(hashtags)} / {len(videos)}")
    if itens:
        fortes = sum(1 for p in itens if p.score_validacao >= 60)
        br = sum(1 for p in itens if p.score_estoque >= 15)
        L.append(f"  Score >= 60 (candidatos fortes)       : {fortes}")
        L.append(f"  Com sinal forte de estoque no Brasil  : {br}")
    L.append("")
    L.append(f"  TOP {min(top, len(itens))} PRODUTOS (score = estoque 35 + escala 35 + natal 20 + tiktok 10)")
    L.append("-" * 100)
    L.append(f"  {'#':>2} {'SCORE':>5}  {'EST':>4} {'ESC':>4} {'NAT':>4} {'TT':>3}  {'DIAS':>4} {'CRIAT':>5}  PÁGINA / PRODUTO")
    for i, p in enumerate(itens[:top], 1):
        a = p.anuncio
        nome = p.produto_llm or a.titulo or " ".join(a.copy.split())[:45]
        L.append(
            f"  {i:>2} {p.score_validacao:>5.1f}  {p.score_estoque:>4.0f} {p.score_escala:>4.0f} "
            f"{p.score_natal:>4.0f} {p.score_tiktok:>3.0f}  {a.dias_ativo if a.dias_ativo is not None else '-':>4} "
            f"{a.anuncios_semelhantes:>5}  {a.pagina[:28]} | {nome[:50]}"
        )
        sinais = ", ".join(p.termos_estoque[:4]) or "sem sinal de estoque BR"
        L.append(f"  {'':>14}estoque: {sinais}")
        if p.termos_negativos:
            L.append(f"  {'':>14}ALERTA importação: {', '.join(p.termos_negativos)}")
        if a.link_destino:
            L.append(f"  {'':>14}{a.link_destino[:80]}")
    if hashtags:
        L.append("")
        L.append("  HASHTAGS TIKTOK (BR) POR VISUALIZAÇÕES")
        L.append("-" * 100)
        for h in sorted(hashtags, key=lambda x: x.visualizacoes, reverse=True)[:10]:
            L.append(f"  #{h.nome:<28} views {_fmt(h.visualizacoes):>8}   posts {_fmt(h.publicacoes):>7}")
    if videos:
        L.append("")
        L.append("  VÍDEOS EM ALTA")
        L.append("-" * 100)
        for v in sorted(videos, key=lambda x: x.visualizacoes, reverse=True)[:8]:
            L.append(f"  {_fmt(v.visualizacoes):>8} views  eng {v.engajamento * 100:4.1f}%  {' '.join(v.descricao.split())[:70]}")
    if termos_tiktok:
        L.append("")
        L.append("  PALAVRAS QUE MAIS APARECEM NOS VÍDEOS EM ALTA: " + ", ".join(list(termos_tiktok)[:20]))
    L.append(barra)
    L.append("  Lembrete: score alto = sinal para investigar, não garantia de venda. Valide o fornecedor,")
    L.append("  o prazo real até o cliente e a margem (custo + frete + taxas + anúncio) antes de anunciar.")
    L.append(barra)
    return "\n".join(L)
