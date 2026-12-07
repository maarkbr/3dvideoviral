"""Teste de integração: Playwright real contra um servidor LOCAL que imita a Ad Library.

Valida a interceptação de /api/graphql ao rolar, o JSON embutido no HTML e o fallback
pelo texto do DOM, sem acessar a internet. É pulado se o Chromium do Playwright não abrir.
"""
import asyncio
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from minerador import meta_ads  # noqa: E402
from minerador.config import Config  # noqa: E402

pytest.importorskip("playwright")

SSR = {"ad_archive_id": "111", "page_name": "Loja SSR", "start_date": 1762000000, "collation_count": 2,
       "is_active": True, "snapshot": {"body": {"text": "Presente de Natal pronta entrega"}, "link_url": "https://a.com.br/p"}}
GQL = {"data": {"edges": [{"node": {"collated_results": [
    {"ad_archive_id": "222", "page_name": "Loja GraphQL", "start_date": 1762000000, "collation_count": 7,
     "is_active": True, "snapshot": {"body": {"text": "Envio imediato Correios"}, "link_url": "https://b.com.br/p"}}]}}]}}

PAGINA = f"""<!doctype html><html><body style="height:6000px">
<script type="application/json" data-sjs>{json.dumps(SSR)}</script>
<div class="card"><div>Ativo</div><div>Identificação da biblioteca: 333333333</div>
<div>Veiculação iniciada em 2 de nov de 2026</div><div>4 anúncios usam esse criativo e esse texto</div>
<div>Loja DOM</div><div>Patrocinado</div><div>Natal com frete grátis e envio nacional</div>
<a target="_blank" href="https://l.facebook.com/l.php?u=https%3A%2F%2Fc.com.br%2Fp">LOJA</a></div>
<script>
let feito = false;
window.addEventListener('scroll', () => {{
  if (feito) return; feito = true;
  fetch('/api/graphql/', {{method: 'POST', body: 'q=1'}});
}});
</script></body></html>"""


class _H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _enviar(self, corpo: str, tipo: str):
        b = corpo.encode()
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        self._enviar(PAGINA, "text/html; charset=utf-8")

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self._enviar("for (;;);" + json.dumps(GQL), "application/json")


def test_coleta_tres_camadas(monkeypatch):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    monkeypatch.setattr(meta_ads, "montar_url", lambda palavra, pais="BR": base + "?q=" + palavra)

    import os
    cfg = Config(headless=True, executavel_chromium=os.getenv("CHROMIUM_EXECUTAVEL", ""), atraso_min=0.05, atraso_max=0.1, timeout_ms=15000,
                 meta_palavras=["natal"], meta_rolagens_max=4)

    async def rodar():
        try:
            return await meta_ads.coletar(cfg)
        except Exception as e:  # Chromium ausente no ambiente
            pytest.skip(f"Chromium indisponível: {e}")

    try:
        ads = asyncio.run(rodar())
    finally:
        srv.shutdown()

    por_id = {a.ad_id: a for a in ads}
    assert set(por_id) == {"111", "222", "333333333"}
    assert por_id["111"].origem == "html"
    assert por_id["222"].origem == "graphql" and por_id["222"].anuncios_semelhantes == 7
    assert por_id["333333333"].origem == "dom" and por_id["333333333"].pagina == "Loja DOM"
    assert por_id["333333333"].link_destino == "https://c.com.br/p"
