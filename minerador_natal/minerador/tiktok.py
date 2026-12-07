"""Coleta de tendências no TikTok (Brasil).

Fontes, todas públicas e lidas pela interceptação das respostas JSON que as páginas
já carregam (sem depender de seletores CSS):
1. **Creative Center: hashtags populares no BR** (ranking, publicações, visualizações).
2. **Creative Center: detalhe de cada hashtag-alvo** (#natal, #presentedenatal...).
3. **Creative Center: Top Ads com a palavra-chave** (anúncios com melhor desempenho).
4. **tiktok.com/tag/<hashtag>**: vídeos com plays, curtidas, comentários e compartilhamentos.
   O TikTok bloqueia com frequência visitantes sem login. Se vier vazio, use
   HEADLESS=false + PERFIL_NAVEGADOR e faça login uma vez.
"""
from __future__ import annotations

import logging
from typing import Any, Iterable

from .config import Config
from .modelos import HashtagTikTok, VideoTikTok
from .util_json import carregar_jsons, como_int, jsons_do_html, percorrer

log = logging.getLogger(__name__)

CC = "https://ads.tiktok.com/business/creativecenter"


def url_hashtags_populares(periodo: int) -> str:
    return f"{CC}/inspiration/popular/hashtag/pc/pt?countryCode=BR&period={periodo}"


def url_hashtag_detalhe(tag: str, periodo: int) -> str:
    return f"{CC}/hashtag/{tag}/pc/pt?countryCode=BR&period={periodo}"


def url_top_ads(palavra: str, periodo: int) -> str:
    return f"{CC}/inspiration/topads/pc/pt?period={periodo}&region=BR&keyword={palavra}"


def url_tag(tag: str) -> str:
    return f"https://www.tiktok.com/tag/{tag}?lang=pt-BR"


# ---------------------------------------------------------------- parsing

def _eh_hashtag(d: dict) -> bool:
    return "hashtag_name" in d and isinstance(d.get("hashtag_name"), str)


def _eh_video(d: dict) -> bool:
    return "id" in d and "desc" in d and isinstance(d.get("stats") or d.get("statsV2"), dict)


def _eh_top_ad(d: dict) -> bool:
    return "ad_title" in d and ("like" in d or "ctr" in d)


def hashtags_de_jsons(objetos: Iterable[Any], origem: str) -> list[HashtagTikTok]:
    saida: dict[str, HashtagTikTok] = {}
    for obj in objetos:
        for d in percorrer(obj, _eh_hashtag):
            nome = d["hashtag_name"].strip().lstrip("#").lower()
            if not nome:
                continue
            h = HashtagTikTok(
                nome=nome,
                publicacoes=como_int(d.get("publish_cnt") or d.get("publish_count")),
                visualizacoes=como_int(d.get("video_views") or d.get("vv")),
                ranking=como_int(d.get("rank")) or None,
                origem=origem,
            )
            atual = saida.get(nome)
            if not atual or h.visualizacoes > atual.visualizacoes:
                saida[nome] = h
    return list(saida.values())


def videos_de_jsons(objetos: Iterable[Any], hashtag: str) -> list[VideoTikTok]:
    saida: dict[str, VideoTikTok] = {}
    for obj in objetos:
        for d in percorrer(obj, _eh_video):
            st = d.get("statsV2") or d.get("stats") or {}
            autor = d.get("author")
            autor = autor.get("uniqueId", "") if isinstance(autor, dict) else str(autor or "")
            vid = str(d["id"])
            saida[vid] = VideoTikTok(
                video_id=vid,
                descricao=str(d.get("desc") or ""),
                autor=autor,
                visualizacoes=como_int(st.get("playCount")),
                curtidas=como_int(st.get("diggCount")),
                comentarios=como_int(st.get("commentCount")),
                compartilhamentos=como_int(st.get("shareCount")),
                hashtag_origem=hashtag,
                link=f"https://www.tiktok.com/@{autor}/video/{vid}" if autor else "",
            )
        for d in percorrer(obj, _eh_top_ad):
            vid = str(d.get("id") or d.get("material_id") or d.get("ad_title"))
            vinfo = d.get("video_info") or {}
            saida.setdefault(vid, VideoTikTok(
                video_id=vid,
                descricao=str(d.get("ad_title") or ""),
                autor=str(d.get("brand_name") or ""),
                visualizacoes=como_int(d.get("play") or d.get("vv") or vinfo.get("vv")),
                curtidas=como_int(d.get("like")),
                comentarios=como_int(d.get("comment")),
                compartilhamentos=como_int(d.get("share")),
                hashtag_origem=f"topads:{hashtag}",
                link=f"{CC}/topads/{vid}/pc/pt" if d.get("id") else "",
            ))
    return list(saida.values())


# ---------------------------------------------------------------- coleta

async def _capturar(contexto, url: str, cfg: Config, filtro_url: tuple[str, ...], rolagens: int) -> list[Any]:
    """Abre a URL, rola e devolve todos os JSON interceptados + os embutidos no HTML."""
    from .navegador import fechar_popups, ir_para, rolar

    capturados: list[Any] = []
    pagina = await contexto.new_page()

    async def ao_responder(resp):
        try:
            if resp.status != 200 or not any(f in resp.url for f in filtro_url):
                return
            if "json" not in (resp.headers.get("content-type") or "") and "/api/" not in resp.url:
                return
            capturados.extend(carregar_jsons(await resp.text()))
        except Exception as e:
            log.debug("Resposta ignorada: %s", e)

    pagina.on("response", ao_responder)
    try:
        if not await ir_para(pagina, url, cfg):
            return []
        await fechar_popups(pagina)
        try:
            capturados.extend(jsons_do_html(await pagina.content()))
        except Exception:
            pass
        await rolar(pagina, cfg, rolagens)
    finally:
        try:
            await pagina.close()
        except Exception:
            pass
    return capturados


async def coletar(cfg: Config) -> tuple[list[HashtagTikTok], list[VideoTikTok]]:
    from .navegador import abrir_contexto, pausa

    hashtags: dict[str, HashtagTikTok] = {}
    videos: dict[str, VideoTikTok] = {}
    filtro_cc = ("creative_radar_api", "/api/")
    filtro_tt = ("/api/challenge/item_list", "/api/challenge/detail", "/api/")

    async with abrir_contexto(cfg) as ctx:
        # 1. ranking de hashtags no Brasil
        try:
            log.info("TikTok Creative Center: hashtags populares no BR (%d dias)", cfg.tiktok_periodo)
            jsons = await _capturar(ctx, url_hashtags_populares(cfg.tiktok_periodo), cfg, filtro_cc, 4)
            for h in hashtags_de_jsons(jsons, "populares_br"):
                hashtags[h.nome] = h
            log.info("  %d hashtags no ranking", len(hashtags))
        except Exception as e:
            log.error("Falha no ranking de hashtags: %s", e)

        for tag in cfg.tiktok_hashtags:
            await pausa(cfg)
            # 2. detalhe da hashtag
            try:
                jsons = await _capturar(ctx, url_hashtag_detalhe(tag, cfg.tiktok_periodo), cfg, filtro_cc, 2)
                for h in hashtags_de_jsons(jsons, f"detalhe:{tag}"):
                    if h.nome == tag or h.nome not in hashtags:
                        hashtags[h.nome] = h
                for v in videos_de_jsons(jsons, tag):
                    videos.setdefault(v.video_id, v)
            except Exception as e:
                log.warning("Detalhe #%s falhou: %s", tag, e)

            # 3. top ads com a palavra
            await pausa(cfg)
            try:
                jsons = await _capturar(ctx, url_top_ads(tag, cfg.tiktok_periodo), cfg, filtro_cc, 3)
                for v in videos_de_jsons(jsons, tag):
                    videos.setdefault(v.video_id, v)
            except Exception as e:
                log.warning("Top Ads '%s' falhou: %s", tag, e)

            # 4. vídeos da hashtag no tiktok.com
            await pausa(cfg)
            try:
                jsons = await _capturar(ctx, url_tag(tag), cfg, filtro_tt, 6)
                novos = [v for v in videos_de_jsons(jsons, tag) if v.video_id not in videos]
                novos.sort(key=lambda v: v.visualizacoes, reverse=True)
                for v in novos[: cfg.tiktok_max_videos]:
                    videos[v.video_id] = v
                log.info("  #%s: %d vídeos novos", tag, len(novos[: cfg.tiktok_max_videos]))
            except Exception as e:
                log.warning("Vídeos de #%s falharam: %s", tag, e)

    if not videos and not hashtags:
        log.warning("TikTok não retornou dados. Tente HEADLESS=false com PERFIL_NAVEGADOR logado.")
    return list(hashtags.values()), list(videos.values())
