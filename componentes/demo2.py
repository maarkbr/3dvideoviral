"""Demo v2 da biblioteca (marca2.py): mesmo trecho do corte03 do Gabriel (6,85–37,95 s).
Uso: python demo2.py [--rascunho] [--portao]"""
import json, os, shutil, subprocess, sys, wave
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, r"C:\Cortes\projetos\gabriel-breier_conselho-jovem\scripts")
sys.path.insert(0, r"C:\Cortes\_ferramentas\scripts")
from marca2 import Cena
import base as B
import trilha2

PROJ = r"C:\Cortes\projetos\gabriel-breier_conselho-jovem\corte03"
TRAB = os.path.join(AQUI, "_demo2")
CLI = r"C:\Users\isaac\.claude\skills\hyperframes\scripts\plugin-cli.mjs"
HFCFG = r"C:\Cortes\projetos\teste-html-vs-hyperframes\hyperframes"
INI, D = 6.85, 31.1
CORTES = [3.88, 5.38, 8.05, 8.88, 11.62, 12.72, 16.32, 19.32, 24.08, 27.95]


def montar():
    ped = [{"w": p["w"], "a": round(p["a"] - INI, 3), "b": round(p["b"] - INI, 3)}
           for p in json.load(open(os.path.join(PROJ, "palavras_editadas_v3.json"), encoding="utf-8")) if INI - .02 <= p["a"] < INI + D - .3]
    c = Cena(D, os.path.join(TRAB, "rosto.json"), CORTES)
    # 11 fundo frio no problema
    c.fundo(0.0, 7.6, "frio")
    # 2 palavra-tela N3 (atrás da pessoa): "30 anos × 20"
    c.palavra([('30 anos <span style="color:#E8CF8F">× 20</span>', 2.50, "#F2F0EA")], 2.45, 3.95, nivel=3, fonte=120)
    # 4 odômetro N4 (o número da tese): "10 vezes mais tempo"
    c.odometro(1, 10, 9.75, 10.26, 11.95, nivel=4, fonte=300, sufixo="×")
    # 5 lista N2 (máx. 4 na tela)
    c.lista([("tentativa", "alvo", 13.84), ("erro", "x", 14.42), ("aprendizado", "livro", 14.87),
             ("ação", "raio", 15.28), ("movimento", "sobe", 15.72)], 16.30, nivel=2)
    # 8 órbita N3 (atrás da pessoa, acima da cabeça): "a vida que você quer"
    c.orbita('a vida que <span class="k">você quer</span>', [("casa", 17.80), ("aviao", 18.20), ("cifrao", 18.60), ("coracao", 19.00)],
             17.80, 20.00)
    # 9 painel de vidro N2 (legenda some)
    c.painel("inspiração ou comparação?", 21.40, 22.75, nivel=2, dur_digita=.6)
    # 12 virada + 7 luz pela borda + 11 fundo dourado + punch
    c.virada(23.15, .35)
    c.luz(24.10)
    c.fundo(24.10, D, "ouro")
    # 6 negação N2: "comparação" riscada na palavra dita
    c.negacao("comparação", 26.55, 27.13, 27.40, 27.95, nivel=2)
    # 3 curva N3 no espaço acima da cabeça
    c.curva(29.40, D - .05, [("conseguiu", .45, 29.78), ("chegar lá", .97, 30.46)], nivel=3)
    # 10 câmera: respiração por plano + punch-in só nos N3/N4
    c.camera(punches=[(2.40, 1.06), (10.26, 1.08), (24.10, 1.06)])
    # 1 legenda (some nos focos grandes)
    c.legenda(ped, chaves=("errada", "inferior", "vida", "inspiração", "capacidade"))
    return c


def main():
    rasc = "--rascunho" in sys.argv; portao = "--portao" in sys.argv
    c = montar()
    hf = os.path.join(TRAB, "hf_portao" if portao else "hf"); shutil.rmtree(os.path.join(hf, "assets"), ignore_errors=True); os.makedirs(hf, exist_ok=True)
    shutil.copy(os.path.join(HFCFG, "package.json"), hf)
    cfg = json.load(open(os.path.join(HFCFG, "hyperframes.json"))); cfg["media"]["autoProxy"] = False
    json.dump(cfg, open(os.path.join(hf, "hyperframes.json"), "w"), indent=2)
    preto = os.path.join(TRAB, "preto.mp4")
    if portao and not os.path.exists(preto):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s=1080x1920:r=30:d={D}", "-f", "lavfi", "-i",
                        f"anullsrc=r=48000:cl=stereo", "-t", f"{D}", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", preto], check=True)
    c.escrever(hf, os.path.join(TRAB, "base.mp4"), os.path.join(TRAB, "pessoa.webm"), modo_portao=portao, preto_mp4=preto)
    env = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1"}
    out = os.path.join(TRAB, "silhueta.mp4" if portao else "render.mp4")
    r = subprocess.run(["node", CLI, "render", ".", "-o", out, "-f", "30", "-q", "draft" if (rasc or portao) else "delivery", "--quiet"], cwd=hf,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("render falhou")
    json.dump({"cortes": CORTES, "flashes": c.flashes, "dims": c.dims, "legenda": c.relatorio_legenda, "focos": c.focos, "mudos": c.mudos_musica},
              open(os.path.join(TRAB, "registro.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    if portao:
        print("ok silhueta", out); return
    # trilha com a música muda na virada (a voz continua)
    trilha = os.path.join(TRAB, "trilha.wav")
    trilha2.gerar(trilha, D, "piano", [24.10], modo="final")
    w = wave.open(trilha); sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16 if sw == 2 else np.int32).reshape(-1, ch).astype(np.float64); w.close()
    env_ = np.ones(len(x)); f = int(.02 * sr)
    for a, b in c.mudos_musica:
        i0, i1 = int(a * sr), int(b * sr)
        env_[i0:i1] = 0; env_[max(0, i0 - f):i0] = np.linspace(1, 0, min(f, i0)); env_[i1:i1 + f] = np.linspace(0, 1, len(env_[i1:i1 + f]))
    x = (x * env_[:, None]).astype(np.int16 if sw == 2 else np.int32)
    w = wave.open(trilha, "wb"); w.setnchannels(ch); w.setsampwidth(sw); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()
    saida = os.path.join(AQUI, "demo_componentes_v2.mp4" if not rasc else "_demo2/demo_v2_rascunho.mp4")
    me = B.master(out, trilha, saida, D, musica_db=-22.0, fade_final=True)
    print("ok", saida, me["input_i"], "LUFS", me["input_tp"], "dBTP")


if __name__ == "__main__":
    main()
