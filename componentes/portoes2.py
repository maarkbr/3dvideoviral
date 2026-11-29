"""Portões novos da v2 (lição 25 / manual §9):
(a) sobreposição com a caixa do rosto = 0 quadros (render "silhueta": base invisível, pessoa preta; sobra só o que fica POR CIMA)
(b) luminância do rosto ±8% fora dos momentos de escurecimento
(c) nenhum bloco de legenda termina em palavra proibida
(d) contraste legenda × fundo ≥ 7:1
Uso: python portoes2.py <final.mp4> <silhueta.mp4> <pasta com rosto.json, registro.json, base.mp4>"""
import json, os, subprocess, sys
import numpy as np

W, H = 1080, 1920


def quadros(v, w=270):
    h = int(H * w / W)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def lum(c):
    c = np.array(c) / 255.0
    c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return .2126 * c[..., 0] + .7152 * c[..., 1] + .0722 * c[..., 2]


def escala(t, cortes, dur):
    """Zoom da câmera (respiração 1,00→1,04 por plano), para levar a caixa do rosto ao quadro final."""
    b = [0.0] + [c for c in cortes if .2 < c < dur - .2] + [dur]
    for a, z in zip(b, b[1:]):
        if a <= t < z:
            return 1 + .04 * (t - a) / (z - a)
    return 1.0


def caixa_final(cx, t, cortes, dur):
    s = escala(t, cortes, dur); ox, oy = W / 2, H * .42
    return [ox + (cx[0] - ox) * s, oy + (cx[1] - oy) * s, ox + (cx[2] - ox) * s, oy + (cx[3] - oy) * s]


def main():
    final, silh, pasta = sys.argv[1:4]
    ros = json.load(open(os.path.join(pasta, "rosto.json")))
    reg = json.load(open(os.path.join(pasta, "registro.json"), encoding="utf-8"))
    esc = 270 / W; ok = True
    # (a)
    ruins = []
    for i, fr in enumerate(quadros(silh)):
        if i >= len(ros):
            break
        x0, y0, x1, y1 = [int(v * esc) for v in caixa_final(ros[i]["caixa"], i / 30, reg["cortes"], len(ros) / 30)]
        reg_ = fr[max(0, y0):y1, max(0, x0):x1].max(2)
        if (reg_ > 70).mean() > .004:
            ruins.append(round(i / 30, 2))
    print(f"(a) quadros com elemento sobre o rosto: {len(ruins)}" + (f" -> {ruins[:12]}" if ruins else "") + f" -> {'OK' if not ruins else 'FALHA'}")
    ok &= not ruins
    # (b) luminância média do rosto por plano (entre cortes), fora da virada, do flash N4 e do fade final
    dur = len(ros) / 30; excl = reg["dims"] + reg["flashes"] + [(dur - .6, dur)]
    bordas = [0.0] + [c for c in reg["cortes"] if .2 < c < dur - .2] + [dur]
    por_plano = {}
    for i, fr in enumerate(quadros(final)):
        if i >= len(ros):
            break
        t = i / 30
        if any(a - .05 <= t <= b + .3 for a, b in excl):
            continue
        x0, y0, x1, y1 = [int(v * esc) for v in caixa_final(ros[i]["caixa"], t, reg["cortes"], dur)]
        r = fr[max(0, y0):y1, max(0, x0):x1].astype(np.float32)
        k = max(j for j, bb in enumerate(bordas[:-1]) if t >= bb)
        por_plano.setdefault(k, []).append(float((.2126 * r[..., 0] + .7152 * r[..., 1] + .0722 * r[..., 2]).mean()))
    medias = np.array([np.mean(v) for v in por_plano.values()]); med = np.median(medias)
    var = np.abs(medias / med - 1) * 100
    print(f"(b) luminância média do rosto por plano: {', '.join(f'{m:.0f}' for m in medias)} | variação máx {var.max():.1f}% -> {'OK' if var.max() <= 8 else 'FALHA'}")
    ok &= var.max() <= 8
    # (c)
    maus = [b for a, b, m in reg["legenda"] if m]
    print(f"(c) blocos de legenda terminando em palavra proibida: {len(maus)} de {len(reg['legenda'])}" + (f" -> {maus}" if maus else "") + f" -> {'OK' if not maus else 'FALHA'}")
    ok &= not maus
    # (d) contraste efetivo: texto (pixels claros e neutros) × anel de 3–8 px em volta das letras, no vídeo final
    import cv2
    fs = list(quadros(final, w=W))
    cs = []
    for a, txt, _ in reg["legenda"]:
        i = min(len(fs) - 1, int((a + .35) * 30))
        reg_ = fs[i][1200:1420, 60:960].astype(np.float32) / 255
        L = lum(reg_ * 255); sat = reg_.max(2) - reg_.min(2)
        txt_m = ((L > .70) & (sat < .12)).astype(np.uint8)
        if txt_m.sum() < 200:
            continue
        anel = cv2.dilate(txt_m, np.ones((17, 17), np.uint8)) - cv2.dilate(txt_m, np.ones((7, 7), np.uint8))
        Lt = float(np.median(L[txt_m > 0])); Lb = float(np.percentile(L[anel > 0], 75))
        cs.append(((Lt + .05) / (Lb + .05), txt))
    mn = min(cs)[0]
    print(f"(d) contraste efetivo da legenda (texto × anel em volta, p75): mínimo {mn:.1f}:1, mediana {np.median([c for c, _ in cs]):.1f}:1 "
          f"em {len(cs)} blocos -> {'OK' if mn >= 7 else 'FALHA'}" + ("" if mn >= 7 else f" (pior: {min(cs)[1]})"))
    ok &= mn >= 7
    print("RESULTADO:", "PASSOU" if ok else "FALHOU")


if __name__ == "__main__":
    main()
