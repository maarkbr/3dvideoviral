"""Demo da biblioteca: trecho de 6,85–37,95 s do corte03 v3 do Gabriel Breier, com os 12 componentes no lugar certo.
Uso: python demo.py [--rascunho]"""
import json, os, shutil, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, r"C:\Cortes\projetos\gabriel-breier_conselho-jovem\scripts")
sys.path.insert(0, r"C:\Cortes\_ferramentas\scripts")
from marca import Cena, filtro_mudos
import base as B
import trilha2

PROJ = r"C:\Cortes\projetos\gabriel-breier_conselho-jovem\corte03"
CLI = r"C:\Users\isaac\.claude\skills\hyperframes\scripts\plugin-cli.mjs"
HFCFG = r"C:\Cortes\projetos\teste-html-vs-hyperframes\hyperframes"
INI, FIM = 6.85, 37.95
D = round(FIM - INI, 3)


def main():
    rasc = "--rascunho" in sys.argv
    trab = os.path.join(AQUI, "_demo"); os.makedirs(trab, exist_ok=True)
    base = os.path.join(trab, "base.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{INI}", "-t", f"{D}", "-i", os.path.join(PROJ, "base_v3.mp4"),
                    "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", base], check=True)
    ped = [{"w": p["w"], "a": round(p["a"] - INI, 3), "b": round(p["b"] - INI, 3)}
           for p in json.load(open(os.path.join(PROJ, "palavras_editadas_v3.json"), encoding="utf-8")) if INI - 0.02 <= p["a"] < FIM - 0.3]
    c = Cena(D)
    c.progresso()
    # 10 câmera + 11 fundo frio (fase do problema)
    c.punch(0.0)
    c.fundo(0.0, 7.6, "frio")
    # 2 palavra-tela: "30 anos × 20"
    c.palavra([("30 anos", 2.50), ('<span class="k">× 20</span>', 3.40)], 2.45, 3.95, fonte=170)
    # 6 negação: "comparação" riscada na palavra "errada"
    c.negacao('comparação', 4.05, 4.75, 5.00, 5.45, top=300, fonte=96)
    # 10 respiro de câmera
    c.respiro(5.5, 7.6)
    # 4 odômetro: "10 vezes mais tempo"
    c.odometro(1, 10, 9.75, 10.26, 11.95, top=520, fonte=230, sufixo="×", rotulo="mais tempo")
    # 5 lista: tentativa, erro, aprendizado, ação, movimento
    c.lista([("tentativa", "alvo", 13.84), ("erro", "x", 14.42), ("aprendizado", "livro", 14.87),
             ("ação", "raio", 15.28), ("movimento", "sobe", 15.72)], 16.3, top=1020, tam=130)
    # 8 órbita (N4): pessoas que têm "a vida que você quer"
    c.orbita('<div class="tela" style="font-size:96px;line-height:1.02">a vida que<br><span class="k">você quer</span></div>',
             [("pessoa", 16.40), ("pessoa", 16.95), ("estrela", 17.56), ("chave", 18.30)], 16.30, 19.30, top=400)
    # 9 painel de vidro digitado
    c.painel("inspiração ou comparação?", 19.45, 23.05, top=1000, dur_digita=0.9)
    # 12 silêncio + corte antes do clímax
    c.silencio(23.15, 24.10)
    # 7 luz dourada na virada + 11 fundo dourado (fase da solução)
    c.luz(24.10)
    c.fundo(24.10, D, "ouro")
    c.punch(24.10, de=1.10, som=False)
    # 2 palavra-tela: inspiração / comparação riscada
    c.palavra([('<span class="k">inspiração</span>', 26.25),
               ('<span style="font-size:.6em;text-decoration:line-through;text-decoration-color:#B3261E;text-decoration-thickness:10px;color:#9A9AA0">comparação</span>', 27.13)],
              26.15, 27.85, fonte=150)
    # 3 curva dourada: "a pessoa conseguiu chegar lá"
    c.curva(28.0, D - 0.05, [("inspiração", .22, 28.28), ("conseguiu", .62, 29.78), ("chegar lá", .97, 30.46)], top=360, dur=2.4)
    # 1 legenda karaokê (some onde outro componente já mostra a fala)
    c.karaoke(ped, chaves=("errada", "inferior", "vida", "inspiração", "capacidade"),
              ocultar=[(2.35, 3.95), (13.7, 16.3), (26.05, 27.85)], fim_fala=30.75)
    # fade final para preto
    c.h.append(f'<div class="clip" data-start="{D - 0.5:.3f}" data-duration="0.5" data-track-index="7" style="position:absolute;inset:0;z-index:60">'
               f'<div id="fimpreto" style="position:absolute;inset:0;background:#050505;opacity:0"></div></div>')
    c.t(f'tl.to("#fimpreto",{{opacity:1,duration:.48,ease:"power1.in"}},{D - 0.5:.3f});')

    hf = os.path.join(trab, "hf"); shutil.rmtree(os.path.join(hf, "assets"), ignore_errors=True); os.makedirs(hf, exist_ok=True)
    for f in ("hyperframes.json", "package.json"):
        shutil.copy(os.path.join(HFCFG, f), hf)
    c.escrever(hf, base)
    env = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1"}
    out = os.path.join(trab, "render.mp4")
    r = subprocess.run(["node", CLI, "render", ".", "-o", out, "-f", "30", "-q", "draft" if rasc else "delivery", "--quiet"], cwd=hf,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("render falhou")
    trilha = os.path.join(trab, "trilha.wav")
    trilha2.gerar(trilha, D, "piano", [24.10], modo="final")
    mix = os.path.join(trab, "mix.mp4")
    me = B.master(out, trilha, mix, D, musica_db=-22.0, fade_final=True)
    saida = os.path.join(AQUI, "demo_componentes.mp4" if not rasc else "_demo/demo_rascunho.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-c:v", "copy", "-af", filtro_mudos(c.mudos), "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", saida], check=True)
    print("ok", saida, me["input_i"], "LUFS", me["input_tp"], "dBTP | mudos:", c.mudos)


if __name__ == "__main__":
    main()
