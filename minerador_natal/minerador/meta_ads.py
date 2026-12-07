"""Coleta de anúncios ativos no Brasil na Meta Ad Library.

São três camadas de extração, da mais robusta para a mais frágil:
1. **Rede (GraphQL):** intercepta as respostas JSON que a própria página carrega
   ao rolar. Não depende de seletores CSS e traz `collation_count`
   ("N anúncios usam este criativo e texto"), que é o sinal de escala.
2. **HTML (SSR):** os primeiros resultados vêm embutidos em <script type="application/json">.
3. **DOM (texto visível):** último recurso. Localiza os cards pelo texto
   "Identificação da biblioteca"/"Library ID" e extrai as datas por regex.

Se a Meta mudar o layout, as camadas 1 e 2 normalmente continuam funcionando.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timedelta, timezone
from typing import Any, Iterable
from urllib.parse import parse_qs, quote_plus, unquote, urlparse

from .config import Config
from .modelos import AnuncioMeta
from .util_json import carregar_jsons, como_int, jsons_do_html, percorrer

log = logging.getLogger(__name__)

URL_BASE = "https://www.facebook.com/ads/library/"


def montar_url(palavra: str, pais: str = "BR") -> str:
    return (
        f"{URL_BASE}?active_status=active&ad_type=all&country={pais}"
        f"&q={quote_plus(palavra)}&search_type=keyword_unordered&media_type=all"
    )


# ---------------------------------------------------------------- parsing JSON

def _texto(v: Any) -> str:
    if isinstance(v, dict):
        return str(v.get("text") or v.get("markup", {}).get("__html", "") or "")
    return str(v or "")


def _limpar_template(t: str) -> str:
    # anúncios de catálogo vêm com "{{product.name}}" no lugar do texto
    return re.sub(r"\{\{[^}]+\}\}", "", t or "").strip()


def desembrulhar_link(url: str) -> str:
    """Converte l.facebook.com/l.php?u=... no link real de destino."""
    if not url:
        return ""
    try:
        p = urlparse(url)
        if p.netloc.endswith("facebook.com") and p.path.startswith("/l.php"):
            u = parse_qs(p.query).get("u", [""])[0]
            return unquote(u) or url
    except Exception:
        pass
    return url


def _data(v: Any) -> datetime | None:
    try:
        n = int(v)
        if n > 10_000_000_000:  # milissegundos
            n //= 1000
        return datetime.fromtimestamp(n, tz=timezone.utc) if n > 0 else None
    except (TypeError, ValueError):
        return None


def anuncio_de_no(no: dict, palavra: str = "", origem: str = "graphql") -> AnuncioMeta | None:
    """Converte um nó do GraphQL/SSR em AnuncioMeta. Retorna None se faltar o essencial."""
    ad_id = str(no.get("ad_archive_id") or no.get("adArchiveID") or "").strip()
    if not ad_id:
        return None
    snap = no.get("snapshot") or {}
    cards = snap.get("cards") or []
    copy = _limpar_template(_texto(snap.get("body")))
    titulo = _limpar_template(_texto(snap.get("title")))
    link = snap.get("link_url") or ""
    if cards and isinstance(cards, list):
        c0 = cards[0] if isinstance(cards[0], dict) else {}
        copy = copy or _limpar_template(_texto(c0.get("body")))
        titulo = titulo or _limpar_template(_texto(c0.get("title")))
        link = link or c0.get("link_url") or ""
    pagina = no.get("page_name") or snap.get("page_name") or ""
    plataformas = no.get("publisher_platform") or no.get("publisher_platforms") or []
    return AnuncioMeta(
        ad_id=ad_id,
        pagina=str(pagina).strip(),
        copy=copy,
        titulo=titulo,
        link_destino=desembrulhar_link(str(link)),
        data_inicio=_data(no.get("start_date") or no.get("startDate")),
        ativo=bool(no.get("is_active", True)),
        anuncios_semelhantes=max(1, como_int(no.get("collation_count") or 1)),
        plataformas=[str(p).lower() for p in plataformas] if isinstance(plataformas, list) else [],
        palavra_busca=palavra,
        origem=origem,
    )


def _eh_no_anuncio(d: dict) -> bool:
    return "ad_archive_id" in d and ("snapshot" in d or "page_name" in d)


def extrair_de_jsons(objetos: Iterable[Any], palavra: str = "", origem: str = "graphql") -> list[AnuncioMeta]:
    saida = []
    for obj in objetos:
        for no in percorrer(obj, _eh_no_anuncio):
            a = anuncio_de_no(no, palavra, origem)
            if a:
                saida.append(a)
    return saida


# ---------------------------------------------------------------- parsing DOM

_MESES = {
    "jan": 1, "fev": 2, "feb": 2, "mar": 3, "abr": 4, "apr": 4, "mai": 5, "may": 5,
    "jun": 6, "jul": 7, "ago": 8, "aug": 8, "set": 9, "sep": 9, "out": 10, "oct": 10,
    "nov": 11, "dez": 12, "dec": 12,
}
_RX_DATA_PT = re.compile(r"(?:Veicula[çc][ãa]o iniciada em|Iniciado em)\s+(\d{1,2})\s+de\s+([a-zçã]{3})[a-zçã.]*\s+de\s+(\d{4})", re.I)
_RX_DATA_EN = re.compile(r"Started running on\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2}),\s+(\d{4})", re.I)
_RX_COLACAO = re.compile(r"(\d+)\s+(?:an[úu]ncios?\s+usam|ads?\s+use)", re.I)
_RX_ID = re.compile(r"(?:Identifica[çc][ãa]o da biblioteca|ID da biblioteca|Library ID)\s*[:：]?\s*(\d{6,})", re.I)
_MARCADORES_PATROCINIO = ("Patrocinado", "Sponsored")
_LINHAS_RUIDO = re.compile(
    r"^(Ativo|Active|Inativo|Plataformas|Platforms|Ver detalhes do an[úu]ncio|See ad details|"
    r"Ver detalhes do resumo|See summary details|Este an[úu]ncio tem v[áa]rias vers[õo]es.*|"
    r"This ad has multiple versions.*|Abrir lista suspensa|Open drop-down)$",
    re.I,
)


def data_do_texto(t: str) -> datetime | None:
    m = _RX_DATA_PT.search(t)
    if m:
        dia, mes, ano = int(m.group(1)), _MESES.get(m.group(2).lower()[:3]), int(m.group(3))
    else:
        m = _RX_DATA_EN.search(t)
        if not m:
            return None
        mes, dia, ano = _MESES.get(m.group(1).lower()[:3]), int(m.group(2)), int(m.group(3))
    if not mes:
        return None
    try:
        return datetime(ano, mes, dia, tzinfo=timezone.utc)
    except ValueError:
        return None


def anuncio_de_texto_card(texto: str, href: str = "", palavra: str = "") -> AnuncioMeta | None:
    """Interpreta o texto visível de um card da biblioteca (fallback do DOM)."""
    m = _RX_ID.search(texto or "")
    if not m:
        return None
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    pagina, copy_linhas = "", []
    for i, l in enumerate(linhas):
        if l in _MARCADORES_PATROCINIO:
            pagina = linhas[i - 1] if i > 0 else ""
            for l2 in linhas[i + 1:]:
                if _LINHAS_RUIDO.match(l2):
                    continue
                if re.match(r"^[A-Z0-9.-]+\.[A-Z]{2,}(\.[A-Z]{2})?$", l2):  # LOJA.COM.BR (legenda do link)
                    break
                copy_linhas.append(l2)
            break
    mc = _RX_COLACAO.search(texto)
    return AnuncioMeta(
        ad_id=m.group(1),
        pagina=pagina,
        copy="\n".join(copy_linhas[:12]),
        link_destino=desembrulhar_link(href),
        data_inicio=data_do_texto(texto),
        anuncios_semelhantes=int(mc.group(1)) if mc else 1,
        palavra_busca=palavra,
        origem="dom",
    )


_JS_CARDS = r"""
() => {
  const rx = /(Identificação da biblioteca|ID da biblioteca|Library ID)\s*[:：]?\s*(\d{6,})/i;
  const rxAll = /(Identificação da biblioteca|ID da biblioteca|Library ID)/gi;
  const out = {};
  for (const el of document.querySelectorAll('div')) {
    const t = el.innerText || '';
    if (t.length < 20 || t.length > 5000) continue;
    const m = t.match(rx);
    if (!m) continue;
    if ((t.match(rxAll) || []).length !== 1) continue;  // um card = um ID
    const id = m[2];
    if (!out[id] || out[id].text.length < t.length) {
      const a = el.querySelector('a[href*="l.facebook.com/l.php"], a[target="_blank"][href^="http"]');
      out[id] = { text: t, href: a ? a.href : '' };
    }
  }
  return Object.entries(out).map(([id, v]) => ({ id, text: v.text, href: v.href }));
}
"""


# ---------------------------------------------------------------- coleta

def _mesclar(destino: dict[str, AnuncioMeta], novos: Iterable[AnuncioMeta]) -> int:
    """Deduplica por ad_id. Prefere a versão mais completa (rede > html > dom)."""
    prioridade = {"graphql": 3, "html": 2, "demo": 3, "dom": 1}
    adicionados = 0
    for a in novos:
        atual = destino.get(a.ad_id)
        if atual is None:
            destino[a.ad_id] = a
            adicionados += 1
        elif prioridade.get(a.origem, 0) > prioridade.get(atual.origem, 0):
            destino[a.ad_id] = a
    return adicionados


async def coletar_palavra(contexto, palavra: str, cfg: Config) -> list[AnuncioMeta]:
    from .navegador import fechar_popups, ir_para, pausa, rolar

    encontrados: dict[str, AnuncioMeta] = {}
    pagina = await contexto.new_page()

    async def ao_responder(resp):
        try:
            if "/api/graphql" not in resp.url or resp.status != 200:
                return
            corpo = await resp.text()
            if "ad_archive_id" not in corpo:
                return
            _mesclar(encontrados, extrair_de_jsons(carregar_jsons(corpo), palavra, "graphql"))
        except Exception as e:  # corpo indisponível, página fechada etc.
            log.debug("Resposta ignorada: %s", e)

    pagina.on("response", ao_responder)
    try:
        url = montar_url(palavra)
        log.info("Meta Ad Library: buscando '%s'", palavra)
        if not await ir_para(pagina, url, cfg):
            return []
        await fechar_popups(pagina)

        # camada 2: dados embutidos no HTML
        try:
            html = await pagina.content()
            _mesclar(encontrados, extrair_de_jsons(jsons_do_html(html), palavra, "html"))
        except Exception as e:
            log.debug("Sem JSON no HTML: %s", e)

        # rolagem dispara as chamadas GraphQL (camada 1)
        await rolar(
            pagina, cfg, cfg.meta_rolagens_max,
            condicao_parada=lambda: len(encontrados) >= cfg.meta_max_por_palavra,
        )
        await pausa(cfg, 0.5)

        # camada 3: texto dos cards, se as anteriores vieram vazias ou incompletas
        try:
            cards = await pagina.evaluate(_JS_CARDS)
            do_dom = [a for c in cards if (a := anuncio_de_texto_card(c["text"], c.get("href", ""), palavra))]
            n = _mesclar(encontrados, do_dom)
            if n:
                log.info("  +%d anúncios lidos pelo texto da página (fallback DOM)", n)
        except Exception as e:
            log.debug("Fallback DOM falhou: %s", e)

        if not encontrados:
            titulo = ""
            try:
                titulo = await pagina.title()
            except Exception:
                pass
            log.warning(
                "  Nenhum anúncio lido para '%s' (título da página: %r). Possível login/captcha: "
                "rode com HEADLESS=false e PERFIL_NAVEGADOR para resolver manualmente.", palavra, titulo,
            )
    finally:
        try:
            await pagina.close()
        except Exception:
            pass
    lista = list(encontrados.values())[: cfg.meta_max_por_palavra]
    log.info("  '%s': %d anúncios coletados", palavra, len(lista))
    return lista


async def coletar(cfg: Config) -> list[AnuncioMeta]:
    """Roda todas as palavras-chave e devolve anúncios únicos (sem o filtro de dias)."""
    from .navegador import abrir_contexto, pausa

    todos: dict[str, AnuncioMeta] = {}
    async with abrir_contexto(cfg) as ctx:
        for i, palavra in enumerate(cfg.meta_palavras):
            try:
                _mesclar(todos, await coletar_palavra(ctx, palavra, cfg))
            except Exception as e:
                log.error("Erro inesperado na palavra '%s': %s", palavra, e)
            if i < len(cfg.meta_palavras) - 1:
                await pausa(cfg, 2.0)  # intervalo maior entre buscas
    return list(todos.values())


def filtrar_por_dias(anuncios: list[AnuncioMeta], dias_minimos: int, agora: datetime | None = None) -> list[AnuncioMeta]:
    """Mantém anúncios ativos com data de início há pelo menos `dias_minimos` dias."""
    agora = agora or datetime.now(timezone.utc)
    limite = agora - timedelta(days=dias_minimos)
    return [a for a in anuncios if a.ativo and a.data_inicio and a.data_inicio <= limite]
