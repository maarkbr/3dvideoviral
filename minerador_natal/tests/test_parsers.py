import json
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from minerador import classificador, meta_ads, tiktok  # noqa: E402
from minerador.modelos import AnuncioMeta  # noqa: E402
from minerador.util_json import carregar_jsons, como_int, jsons_do_html  # noqa: E402

DADOS = RAIZ / "dados_exemplo"


def _meta_demo():
    blocos = json.loads((DADOS / "meta_graphql_exemplo.json").read_text(encoding="utf-8"))
    out = []
    for b in blocos:
        out += meta_ads.extrair_de_jsons([b["resposta"]], b["palavra"])
    return out


def test_carregar_jsons_multilinha_e_prefixo():
    corpo = 'for (;;);{"a":1}\n{"b":2}\nlixo\n'
    assert carregar_jsons(corpo) == [{"a": 1}, {"b": 2}]
    assert carregar_jsons('{"x": [1,2]}') == [{"x": [1, 2]}]
    assert carregar_jsons("") == []


def test_como_int():
    assert como_int("1,2M") == 1_200_000
    assert como_int("35.4K") == 35_400
    assert como_int("1.234") == 1234
    assert como_int(None) == 0 and como_int("abc") == 0


def test_jsons_do_html():
    html = '<html><script type="application/json" data-sjs>{"ad_archive_id":"1","page_name":"X"}</script></html>'
    ads = meta_ads.extrair_de_jsons(jsons_do_html(html), "k", "html")
    assert len(ads) == 1 and ads[0].pagina == "X"


def test_extrai_anuncios_graphql():
    ads = _meta_demo()
    assert len(ads) == 9
    a = next(x for x in ads if x.ad_id.endswith("001"))
    assert a.pagina == "Casa Brasa Store"
    assert a.anuncios_semelhantes == 9
    assert a.data_inicio == datetime(2026, 11, 10, tzinfo=timezone.utc)
    assert "Pronta entrega" in a.copy
    assert a.palavra_busca == "presente de natal"


def test_desembrulha_link_facebook():
    u = "https://l.facebook.com/l.php?u=https%3A%2F%2Floja.com.br%2Fp%3Fa%3D1&h=AT0"
    assert meta_ads.desembrulhar_link(u) == "https://loja.com.br/p?a=1"


def test_filtro_7_dias():
    ads = _meta_demo()
    agora = datetime(2026, 12, 7, tzinfo=timezone.utc)
    f = meta_ads.filtrar_por_dias(ads, 7, agora)
    assert len(f) == 8  # a massinha começou em 04/12
    assert all(x.data_inicio <= datetime(2026, 11, 30, tzinfo=timezone.utc) for x in f)
    sem_data = AnuncioMeta(ad_id="1", pagina="p")
    assert meta_ads.filtrar_por_dias([sem_data], 7, agora) == []


def test_card_dom_pt():
    texto = (
        "Ativo\nIdentificação da biblioteca: 1234567890123\nVeiculação iniciada em 3 de nov de 2026\n"
        "Plataformas\nEste anúncio tem várias versões\n5 anúncios usam esse criativo e esse texto\n"
        "Ver detalhes do anúncio\nLoja Exemplo\nPatrocinado\nPresente de Natal com envio imediato!\n"
        "Pronta entrega em SP.\nLOJAEXEMPLO.COM.BR\nComprar agora"
    )
    a = meta_ads.anuncio_de_texto_card(texto, "https://l.facebook.com/l.php?u=https%3A%2F%2Floja.com.br")
    assert a.ad_id == "1234567890123"
    assert a.pagina == "Loja Exemplo"
    assert a.anuncios_semelhantes == 5
    assert a.data_inicio == datetime(2026, 11, 3, tzinfo=timezone.utc)
    assert "envio imediato" in a.copy and "LOJAEXEMPLO" not in a.copy
    assert a.link_destino == "https://loja.com.br"


def test_card_dom_en():
    texto = "Library ID: 99999999\nStarted running on Nov 20, 2026\nShop X\nSponsored\nGift idea"
    a = meta_ads.anuncio_de_texto_card(texto)
    assert a.data_inicio == datetime(2026, 11, 20, tzinfo=timezone.utc) and a.pagina == "Shop X"


def test_tiktok_parsers():
    tt = json.loads((DADOS / "tiktok_exemplo.json").read_text(encoding="utf-8"))
    hs = tiktok.hashtags_de_jsons(tt["hashtags"], "t")
    vs = tiktok.videos_de_jsons(tt["videos"], "natal")
    assert {h.nome for h in hs} >= {"natal", "presentedenatal"}
    assert len(vs) == 4
    v = max(vs, key=lambda x: x.visualizacoes)
    assert v.visualizacoes == 2_400_000 and v.link.endswith("/video/7400000000000000001")
    assert 0.08 < v.engajamento < 0.09


def test_score_ordenacao_e_sinais():
    ads = meta_ads.filtrar_por_dias(_meta_demo(), 7, datetime(2026, 12, 7, tzinfo=timezone.utc))
    tt = json.loads((DADOS / "tiktok_exemplo.json").read_text(encoding="utf-8"))
    vs = tiktok.videos_de_jsons(tt["videos"], "natal")
    landing = json.loads((DADOS / "landing_exemplo.json").read_text(encoding="utf-8"))
    itens = classificador.pontuar(ads, landing, vs)

    scores = [p.score_validacao for p in itens]
    assert scores == sorted(scores, reverse=True)
    topo = itens[0]
    assert "Espetinho" in topo.anuncio.titulo
    assert topo.anuncios_mesmo_produto == 2  # dois anúncios para a mesma landing
    assert "correios" in topo.termos_estoque and "espetinho" in topo.termos_tiktok
    lua = next(p for p in itens if "Lua" in p.anuncio.titulo)
    assert lua.score_estoque == 0 and lua.termos_negativos  # importado = penalizado
    assert all(0 <= p.score_validacao <= 100 for p in itens)


def test_score_sem_tiktok_nem_landing():
    a = AnuncioMeta(ad_id="1", pagina="P", copy="Presente de Natal, pronta entrega pelos Correios",
                    data_inicio=datetime(2026, 11, 1, tzinfo=timezone.utc))
    (p,) = classificador.pontuar([a])
    assert p.score_tiktok == 0 and p.score_estoque > 0 and p.score_natal > 0


def test_combinar_llm():
    a = AnuncioMeta(ad_id="1", pagina="P", copy="x", data_inicio=datetime(2026, 11, 1, tzinfo=timezone.utc))
    (p,) = classificador.pontuar([a])
    regras = p.score_validacao
    p.score_llm = 100.0
    classificador.combinar_llm(p)
    assert p.score_validacao == round(0.7 * regras + 30, 1)
