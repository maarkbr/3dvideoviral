"""Ponto de entrada: python main.py [--demo] [--fontes meta,tiktok] [--sem-landing] [--llm]"""
from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path

from minerador import classificador, meta_ads, saida, tiktok
from minerador.config import RAIZ, Config

log = logging.getLogger("minerador")


def _args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Minera e valida produtos de Natal (Meta Ad Library + TikTok).")
    ap.add_argument("--demo", action="store_true", help="Usa os dados de exemplo (sem internet) para testar o pipeline")
    ap.add_argument("--fontes", default="meta,tiktok", help="Fontes a coletar: meta,tiktok (padrão: ambas)")
    ap.add_argument("--sem-landing", action="store_true", help="Não visita as landing pages")
    ap.add_argument("--llm", action="store_true", help="Ativa a classificação por LLM (sobrepõe USAR_LLM)")
    ap.add_argument("--visivel", action="store_true", help="Abre o navegador na tela (HEADLESS=false)")
    ap.add_argument("--top", type=int, default=15, help="Quantos itens mostrar no relatório")
    ap.add_argument("-v", "--verbose", action="store_true", help="Log detalhado")
    return ap.parse_args()


def _carregar_demo():
    pasta = RAIZ / "dados_exemplo"
    meta_json = json.loads((pasta / "meta_graphql_exemplo.json").read_text(encoding="utf-8"))
    tt_json = json.loads((pasta / "tiktok_exemplo.json").read_text(encoding="utf-8"))
    landing = json.loads((pasta / "landing_exemplo.json").read_text(encoding="utf-8"))
    anuncios = []
    for bloco in meta_json:
        anuncios += meta_ads.extrair_de_jsons([bloco["resposta"]], bloco["palavra"], "demo")
    hashtags = tiktok.hashtags_de_jsons(tt_json["hashtags"], "demo")
    videos = tiktok.videos_de_jsons(tt_json["videos"], "natal")
    return anuncios, hashtags, videos, landing


async def _executar(cfg: Config, a: argparse.Namespace) -> int:
    fontes = {f.strip().lower() for f in a.fontes.split(",")}
    anuncios, hashtags, videos, textos_landing = [], [], [], {}

    if a.demo:
        log.info("MODO DEMO: dados de exemplo FICTÍCIOS (dados_exemplo/). Nada foi acessado na internet.")
        anuncios, hashtags, videos, textos_landing = _carregar_demo()
    else:
        if "meta" in fontes:
            try:
                anuncios = await meta_ads.coletar(cfg)
            except Exception as e:
                log.error("Coleta da Meta falhou: %s", e)
        if "tiktok" in fontes:
            try:
                hashtags, videos = await tiktok.coletar(cfg)
            except Exception as e:
                log.error("Coleta do TikTok falhou: %s", e)

    total = len(anuncios)
    filtrados = meta_ads.filtrar_por_dias(anuncios, cfg.meta_dias_minimos)
    log.info("Filtro: %d de %d anúncios estão ativos há %d+ dias", len(filtrados), total, cfg.meta_dias_minimos)

    if not a.demo and cfg.verificar_landing and not a.sem_landing and filtrados:
        from minerador.landing import buscar_textos
        textos_landing = await buscar_textos([x.link_destino for x in filtrados if x.link_destino], cfg)

    itens = classificador.pontuar(filtrados, textos_landing, videos)

    if (cfg.usar_llm or a.llm) and itens:
        from minerador.llm import classificar
        try:
            await asyncio.to_thread(classificar, itens, cfg)
        except Exception as e:
            log.error("Classificação por LLM falhou (seguindo só com as regras): %s", e)

    arq = saida.salvar_produtos(itens, cfg.pasta_saida)
    arq_tt = saida.salvar_tiktok(hashtags, videos, cfg.pasta_saida) if (hashtags or videos) else None

    print()
    print(saida.relatorio(itens, total, len(filtrados), hashtags, videos,
                          classificador.termos_em_alta(videos), top=a.top))
    print(f"\nCSV de produtos : {arq}")
    if arq_tt:
        print(f"CSV do TikTok   : {arq_tt}")
    return 0 if itens or hashtags or videos else 2


def main() -> int:
    a = _args()
    logging.basicConfig(
        level=logging.DEBUG if a.verbose else logging.INFO,
        format="%(asctime)s %(levelname)-7s %(message)s",
        datefmt="%H:%M:%S",
    )
    if not a.verbose:
        for ruidoso in ("httpx", "httpcore", "asyncio"):
            logging.getLogger(ruidoso).setLevel(logging.WARNING)
    cfg = Config.carregar()
    if a.visivel:
        cfg.headless = False
    try:
        return asyncio.run(_executar(cfg, a))
    except KeyboardInterrupt:
        print("\nInterrompido pelo usuário.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
