"""Regras de negócio: score_validacao (0 a 100).

| Componente      | Peso | O que mede |
|-----------------|------|------------|
| Estoque Brasil  | 35   | Termos de envio nacional na copy e na landing page (menos os termos de importação) |
| Escala          | 35   | collation_count, nº de anúncios do mesmo produto e da mesma página, dias no ar |
| Apelo natalino  | 20   | Presente, Natal, urgência e escassez |
| Sinal TikTok    | 10   | Palavras da copy que também aparecem nos vídeos em alta (ponderado por views) |

Se o LLM estiver ativo: score_validacao = 70% regras + 30% LLM.
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter, defaultdict
from urllib.parse import urlparse

from .modelos import AnuncioMeta, ProdutoAvaliado, VideoTikTok

PESO_ESTOQUE, PESO_ESCALA, PESO_NATAL, PESO_TIKTOK = 35, 35, 20, 10


def normalizar(t: str) -> str:
    t = unicodedata.normalize("NFKD", (t or "").lower())
    return "".join(c for c in t if not unicodedata.combining(c))


# Termos em forma normalizada (sem acento, minúsculos). (rótulo, regex, pontos)
TERMOS_ESTOQUE = [
    ("full", r"\b(mercado ?livre )?full\b", 6),
    ("envio nacional", r"\benvio nacional\b|\benviado do brasil\b|\bestoque (no|nacional|brasil)", 8),
    ("pronta entrega", r"\bpronta entrega\b", 8),
    ("envio imediato", r"\benvio imediato\b|\bdespach\w* (em|no mesmo dia|hoje)|\benvio em 24 ?h|\bpostagem em 24", 7),
    ("correios", r"\bcorreios\b", 6),
    ("sedex/pac", r"\bsedex\b|\bpac\b", 6),
    ("transportadora BR", r"\bjadlog\b|\bloggi\b|\btotal express\b|\bj&t\b|\bkangu\b|\bmelhor envio\b", 5),
    ("SP/origem BR", r"\b(envio|enviado|saindo|sai|despacho) (de|direto de) (sp|sao paulo|santa catarina|sc|parana|pr|minas|mg|rio)\b|\bsao paulo\b|\b-?sp\b", 5),
    ("sem taxas", r"\bsem taxas?\b|\bsem (taxa de )?importacao\b|\bnao paga taxa|\blivre de taxas?", 7),
    ("chega antes do natal", r"\bchega(m)? antes do natal\b|\bentrega antes do natal\b|\bgarantia de entrega", 7),
    ("entrega rápida", r"\bentrega (rapida|expressa|em \d{1,2} dias? uteis)\b|\bchega em \d{1,2} dias", 5),
    ("nota fiscal", r"\bnota fiscal\b|\bcnpj\b", 3),
]
TERMOS_IMPORTACAO = [
    ("prazo longo", r"\b(15|20|25|30|35|40|45) (a|-) ?(30|40|45|50|60) dias\b", 10),
    ("internacional", r"\benvio internacional\b|\bimportad[oa] da china\b|\bvem da china\b", 8),
    ("taxa alfandegária", r"\btaxa(s)? (alfandegaria|de importacao) (por conta|a cargo)", 8),
    ("aliexpress/shein", r"\baliexpress\b|\btemu\b", 6),
]
TERMOS_NATAL = [
    ("natal", r"\bnatal(ino|ina)?\b|\bchristmas\b|\bxmas\b", 5),
    ("presente", r"\bpresente(s|ar)?\b|\bpresenteie\b|\bgift\b", 5),
    ("amigo secreto", r"\bamigo (secreto|oculto)\b", 4),
    ("papai noel/ceia", r"\bpapai noel\b|\bceia\b|\barvore de natal\b|\bfim de ano\b|\breveillon\b|\bano novo\b", 3),
    ("urgência", r"\bso hoje\b|\bultim[oa]s? (unidades|horas|dias|pecas)\b|\bcorr[ae]\b|\bacaba (hoje|em)\b|\bnao perca\b|\btempo limitado\b", 4),
    ("escassez", r"\bestoque limitado\b|\bpoucas unidades\b|\besgota\w*\b|\bquase esgotado\b", 4),
    ("oferta", r"\b(promocao|oferta|desconto|\d{2} ?% off|leve \d+ pague|frete gratis|cupom)\b", 3),
]

STOPWORDS = set(normalizar("""
a o e de da do das dos em no na nos nas um uma uns umas para pra por com sem que se seu sua
seus suas meu minha voce voces ele ela eles elas isso esse essa este esta aqui ali mais menos muito
muita como quando onde qual quais ja nao sim so tambem ate entre sobre apos ou ao aos the and for
you your with this that from fyp foryou foryoupage viral parati paravoce tiktok tiktokmademebuyit
natal presente presentedenatal achadinhos achadinhosdenatal achadinho compre comprar link bio loja
frete gratis hoje agora promo promocao oferta desconto shopee shop envio brasil clique saiba
""").split())


def _casar(texto_norm: str, regras) -> tuple[float, list[str]]:
    pontos, achados = 0.0, []
    for rotulo, rx, pts in regras:
        if re.search(rx, texto_norm):
            pontos += pts
            achados.append(rotulo)
    return pontos, achados


# ---------------------------------------------------------------- agrupamento por produto

def chave_produto(a: AnuncioMeta) -> str:
    """Identifica 'o mesmo produto': domínio + caminho da landing; senão página + título."""
    if a.link_destino:
        try:
            p = urlparse(a.link_destino)
            caminho = re.sub(r"/+$", "", p.path or "")
            if p.netloc:
                return f"{p.netloc.lower().removeprefix('www.')}{caminho.lower()}"
        except Exception:
            pass
    base = normalizar(a.titulo or a.copy[:60])
    base = re.sub(r"[^a-z0-9 ]", "", base)
    return f"{normalizar(a.pagina)}::{' '.join(base.split()[:6])}"


# ---------------------------------------------------------------- TikTok

def tokens(texto: str) -> list[str]:
    t = normalizar(texto)
    t = re.sub(r"https?://\S+|@\w+", " ", t)
    t = t.replace("#", " ")
    return [w for w in re.findall(r"[a-z0-9]{4,}", t) if w not in STOPWORDS and not w.isdigit()]


def termos_em_alta(videos: list[VideoTikTok], top: int = 150) -> dict[str, float]:
    """Pontua palavras pelo log das views dos vídeos em que aparecem (normalizado 0 a 1)."""
    peso: Counter = Counter()
    for v in videos:
        w = math.log10(max(v.visualizacoes, 10)) * (1 + min(v.engajamento, 0.3))
        for tk in set(tokens(v.descricao)):
            peso[tk] += w
    if not peso:
        return {}
    maior = max(peso.values())
    return {k: round(val / maior, 4) for k, val in peso.most_common(top)}


# ---------------------------------------------------------------- score

def pontuar(
    anuncios: list[AnuncioMeta],
    textos_landing: dict[str, str] | None = None,
    videos: list[VideoTikTok] | None = None,
) -> list[ProdutoAvaliado]:
    textos_landing = textos_landing or {}
    em_alta = termos_em_alta(videos or [])

    por_produto: dict[str, list[AnuncioMeta]] = defaultdict(list)
    por_pagina: Counter = Counter()
    for a in anuncios:
        por_produto[chave_produto(a)].append(a)
        por_pagina[normalizar(a.pagina)] += 1

    avaliados: list[ProdutoAvaliado] = []
    for chave, grupo in por_produto.items():
        # representante do grupo = anúncio mais antigo (mais validado); soma a escala do grupo
        grupo.sort(key=lambda x: (x.data_inicio is None, x.data_inicio))
        rep = grupo[0]
        p = ProdutoAvaliado(anuncio=rep, produto_chave=chave)
        p.anuncios_mesmo_produto = len(grupo)
        p.anuncios_mesma_pagina = por_pagina[normalizar(rep.pagina)]
        p.texto_landing = textos_landing.get(rep.link_destino, "")

        copy_total = " ".join(dict.fromkeys(f"{g.titulo} {g.copy}" for g in grupo))
        texto = normalizar(f"{copy_total} {p.texto_landing}")

        # 1. estoque Brasil
        pos, p.termos_estoque = _casar(texto, TERMOS_ESTOQUE)
        neg, p.termos_negativos = _casar(texto, TERMOS_IMPORTACAO)
        p.score_estoque = max(0.0, min(PESO_ESTOQUE, pos * 1.2 - neg))

        # 2. escala
        semelhantes = sum(g.anuncios_semelhantes for g in grupo)
        dias = rep.dias_ativo or 0
        escala = (
            9 * math.log2(1 + semelhantes)                  # 1→9, 3→18, 7→27, 15→36
            + 4 * (p.anuncios_mesmo_produto - 1)
            + 2 * math.log2(max(1, p.anuncios_mesma_pagina))
            + min(6, dias / 5)                               # até +6 por ficar ~30 dias no ar
        )
        p.score_escala = min(PESO_ESCALA, escala)

        # 3. apelo natalino
        pts, p.termos_natal = _casar(texto, TERMOS_NATAL)
        p.score_natal = min(PESO_NATAL, pts)

        # 4. cruzamento com TikTok
        if em_alta:
            presentes = {tk: em_alta[tk] for tk in set(tokens(copy_total)) if tk in em_alta}
            p.termos_tiktok = sorted(presentes, key=presentes.get, reverse=True)[:6]
            p.score_tiktok = min(PESO_TIKTOK, sum(sorted(presentes.values(), reverse=True)[:3]) * 5)

        p.score_validacao = round(p.score_estoque + p.score_escala + p.score_natal + p.score_tiktok, 1)
        avaliados.append(p)

    avaliados.sort(key=lambda x: x.score_validacao, reverse=True)
    return avaliados


def combinar_llm(p: ProdutoAvaliado) -> None:
    """Mistura o score do LLM (0 a 100) com o das regras, se existir."""
    if p.score_llm is None:
        return
    regras = p.score_estoque + p.score_escala + p.score_natal + p.score_tiktok
    p.score_validacao = round(0.7 * regras + 0.3 * p.score_llm, 1)
