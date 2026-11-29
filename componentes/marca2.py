"""Biblioteca de componentes DARK RICO — v2 (lições 18–25).
Camadas (z): base tratada 0 · escurecimento do FUNDO 2 · elementos ATRÁS da pessoa 3 · pessoa recortada (alfa) 4 ·
elementos na FRENTE 6–9 · luz/flash 12 · legenda 20 · escurecimento da virada 25 · grão 30.
Uso: ver demo2.py. A base, a pessoa e a caixa do rosto vêm de prepara_base.py.
"""
import json, math, os, re, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
SFX_DIR = r"C:\Cortes\_ferramentas\sfx-kit\sounds"
GSAP = r"C:\Cortes\_ferramentas\motion\node_modules\gsap\dist\gsap.min.js"
FONTES = r"C:\Cortes\_ferramentas\fontes\Inter-4.1\extras\otf"
W, H = 1080, 1920
SEG_TOPO, SEG_BAIXO, SEG_DIR = int(H * .08), int(H * .80), int(W * .88)     # área segura
OURO, OURO_B, BRANCO, CINZA, VERM = "#C9A45C", "#E8CF8F", "#F2F0EA", "#9A9AA0", "#B3261E"
VOL = {1: 0.0, 2: 0.16, 3: 0.28, 4: 0.42}        # intensidade do som por nível (−18 a −24 dB da voz após o master)
PROIBIDAS = {"o", "a", "os", "as", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
             "com", "por", "para", "pra", "pro", "ao", "aos", "à", "às", "e", "ou", "mas", "que", "se", "como", "porque", "nem"}
ICON = {
    "alvo": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    "x": '<path d="M6 6 L18 18 M18 6 L6 18"/>',
    "livro": '<path d="M4 5 C7 4 10 4 12 6 C14 4 17 4 20 5 V19 C17 18 14 18 12 20 C10 18 7 18 4 19 Z M12 6 V20"/>',
    "raio": '<path d="M13 2 L5 14 H11 L10 22 L19 9 H13 Z"/>',
    "sobe": '<path d="M4 18 L10 12 L14 15 L20 7 M15 7 H20 V12"/>',
    "casa": '<path d="M4 11 L12 4 L20 11 V20 H14 V14 H10 V20 H4 Z"/>',
    "aviao": '<path d="M3 13 L10 11 L13 3 L15 3 L14 11 L21 12 L21 14 L14 14 L13 20 L11 21 L10 15 L3 15 Z"/>',
    "cifrao": '<path d="M16 7 C15 5 13.5 4.5 12 4.5 C9.5 4.5 8 6 8 7.8 C8 12 16 10.5 16 15.5 C16 17.5 14.5 19.5 12 19.5 C10 19.5 8.5 18.7 7.5 17 M12 2.5 V21.5"/>',
    "coracao": '<path d="M12 20 C4 14 3 9.5 5.5 6.5 C7.5 4.3 10.5 4.8 12 7.3 C13.5 4.8 16.5 4.3 18.5 6.5 C21 9.5 20 14 12 20 Z"/>',
    "trofeu": '<path d="M7 4 H17 V9 C17 12 15 14 12 14 C9 14 7 12 7 9 Z M7 6 H4 C4 9 5.5 10.5 7.5 10.5 M17 6 H20 C20 9 18.5 10.5 16.5 10.5 M12 14 V18 M8 20 H16"/>',
}

CSS = r"""
@font-face{font-family:"Inter";src:url(assets/Inter-Black.otf);font-weight:900}
@font-face{font-family:"Inter";src:url(assets/Inter-Bold.otf);font-weight:700}
@font-face{font-family:"Inter";src:url(assets/Inter-BlackItalic.otf);font-weight:900;font-style:italic}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#050505}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Inter";color:#F2F0EA}
#cam{position:absolute;inset:0;transform-origin:50% 42%}
.v{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.cam{position:absolute;inset:0;pointer-events:none}
.atras{z-index:3}.frente{z-index:7}
.dimf{position:absolute;inset:0;background:#050505;opacity:0}
.grao{position:absolute;inset:-40px;opacity:.03;mix-blend-mode:screen;z-index:30;pointer-events:none;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/></filter><rect width='260' height='260' filter='url(%23n)'/></svg>")}
.cap{position:absolute;left:70px;right:150px;display:flex;flex-direction:column;align-items:center;z-index:20;opacity:0}
.cap .ln{display:flex;justify-content:center;column-gap:26px}
.cw{display:inline-block;font-weight:900;font-size:62px;line-height:1.05;letter-spacing:-.01em;color:#F2F0EA;
 -webkit-text-stroke:2px rgba(0,0,0,.35);paint-order:stroke fill;text-shadow:0 2px 6px rgba(0,0,0,.8),0 3px 12px rgba(0,0,0,.65),0 0 30px rgba(0,0,0,.75),0 0 54px rgba(0,0,0,.45)}
.cw.k{color:#E8CF8F}
.big{font-weight:900;letter-spacing:-.035em;line-height:.95;text-align:center;white-space:nowrap}
.big .k{color:#E8CF8F;font-style:italic}
.sw{background-image:linear-gradient(100deg,var(--c) 0%,var(--c) 42%,#FFF7E6 50%,var(--c) 58%,var(--c) 100%);background-size:320% 100%;
 background-position:100% 0;-webkit-background-clip:text;background-clip:text;color:transparent}
.vidro{border-radius:36px;background:rgba(17,18,20,.78);border:1px solid rgba(255,255,255,.10);
 box-shadow:0 30px 90px rgba(0,0,0,.65),inset 0 1px 0 rgba(255,255,255,.08);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px)}
.ico{display:flex;align-items:center;justify-content:center;border-radius:50%;background:rgba(17,18,20,.82);
 border:2px solid rgba(242,240,234,.6);color:#F2F0EA;box-shadow:0 12px 30px rgba(0,0,0,.55)}
.ico svg{width:54%;height:54%}
.rot{font-weight:700;font-size:34px;color:#F2F0EA;text-align:center;margin-top:12px;white-space:nowrap;text-shadow:0 3px 10px rgba(0,0,0,.7)}
.pt{position:absolute;width:6px;height:6px;border-radius:50%;background:#E8CF8F;box-shadow:0 0 10px #C9A45C;opacity:0}
"""


def svg(nome, cor="currentColor", sw=1.8):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICON[nome]}</svg>')


def _limpa(w):
    return re.sub(r"[^\wà-úÀ-Ú-]", "", w.lower())


class Cena:
    def __init__(self, dur, rosto_json, cortes=()):
        self.dur = dur; self.n = 0; self.h = []; self.js = []; self.aud = []; self.sfx_usados = set()
        self.log = []; self.mudos_musica = []; self.ocultar = []; self.dims = []; self.focos = []
        self.rosto = json.load(open(rosto_json)); self.flashes = []
        self.cortes = sorted(cortes)
        self.relatorio_legenda = []

    # ---------- utilidades ----------
    def id(self, p):
        self.n += 1; return f"{p}{self.n}"

    def t(self, s):
        self.js.append(s)

    def caixa(self, t0, t1=None):
        """União das caixas do rosto entre t0 e t1 (px)."""
        t1 = t0 if t1 is None else t1
        bs = [r["caixa"] for r in self.rosto if t0 - 0.05 <= r["t"] <= t1 + 0.05 and r["caixa"]]
        return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]

    def topo_livre(self, t0, t1):
        """Linha de baixo do espaço acima da cabeça (topo da caixa do rosto menos ~cabelo)."""
        return self.caixa(t0, t1)[1] - 150      # caixa do rosto (testa) menos a altura do cabelo

    def camada(self, inner, t0, t1, z="frente", style=""):
        cid = self.id("c")
        self.h.append(f'<div id="{cid}" class="clip cam {z}" data-start="{max(0, t0):.3f}" data-duration="{max(.05, min(self.dur, t1) - max(0, t0)):.3f}" '
                      f'data-track-index="2" style="{style}">{inner}</div>')
        self.log.append((t0, t1, z, re.sub(r"<[^>]+>", " ", inner)[:60]))
        return cid

    def sfx(self, nome, t, nivel=3, vol=None):
        if t < 0 or t >= self.dur - .05:
            return
        sid = self.id("s"); self.sfx_usados.add(nome)
        self.aud.append(f'<audio id="{sid}" class="clip" src="assets/sfx/{nome}.wav" data-start="{t:.3f}" '
                        f'data-volume="{vol if vol is not None else VOL[nivel]}" data-track-index="9"></audio>')

    def foco(self, t0, t1, oculta_legenda=True):
        """Registra o elemento principal (um foco por vez) e esconde a legenda enquanto ele está na tela."""
        self.focos.append((t0, t1))
        if oculta_legenda:
            self.ocultar.append((t0 - .1, t1))

    def entra(self, sel, t, dy=18, blur=8, d=.33, ease="power3.out", esc=None):
        e = f",scale:{esc}" if esc else ""
        e1 = ",scale:1" if esc else ""
        self.t(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},filter:"blur({blur}px)"{e}}},{{opacity:1,y:0,filter:"blur(0px)"{e1},duration:{d},ease:"{ease}"}},{t:.3f});')

    def sai(self, sel, t, d=.22):
        self.t(f'tl.to("{sel}",{{opacity:0,filter:"blur(10px)",duration:{d},ease:"power2.in"}},{t:.3f});')

    # ---------- brilho por nível (lição 21) ----------
    def brilho(self, sel, t, nivel, cor="232,207,143"):
        if nivel == 2:
            self.t(f'tl.set("{sel}",{{filter:"drop-shadow(0 0 12px rgba({cor},.30))"}},{t:.3f});')
        elif nivel == 3:
            self.t(f'tl.fromTo("{sel}",{{filter:"drop-shadow(0 0 12px rgba({cor},0))"}},{{filter:"drop-shadow(0 0 16px rgba({cor},.70))",duration:.08,ease:"none"}},{t:.3f});')
            self.t(f'tl.to("{sel}",{{filter:"drop-shadow(0 0 14px rgba({cor},.35))",duration:.4,ease:"power2.out"}},{t + .08:.3f});')
        elif nivel == 4:
            self.t(f'tl.fromTo("{sel}",{{filter:"drop-shadow(0 0 28px rgba({cor},0))"}},{{filter:"drop-shadow(0 0 28px rgba({cor},.80))",duration:.1,ease:"none"}},{t:.3f});')
            self.t(f'tl.to("{sel}",{{filter:"drop-shadow(0 0 22px rgba({cor},.45))",duration:.6,ease:"power2.out"}},{t + .1:.3f});')

    def varredura(self, sel, t):
        self.t(f'tl.fromTo("{sel} .sw",{{backgroundPosition:"100% 0"}},{{backgroundPosition:"0% 0",duration:.35,ease:"power2.inOut"}},{t:.3f});')

    def flash_n4(self, t, cx, cy):
        """N4: flash suave em toda a tela (+12% em 3 quadros, volta em 300 ms) + partículas douradas saindo do ponto."""
        i = self.id("fl"); self.flashes.append((t, t + .45))
        self.h.append(f'<div class="clip" data-start="{t:.3f}" data-duration=".5" data-track-index="5" style="position:absolute;inset:0;z-index:12;pointer-events:none">'
                      f'<div id="{i}" style="position:absolute;inset:0;background:#FFF6E2;mix-blend-mode:screen;opacity:0"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:.12,duration:.1,ease:"none"}},{t:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:.3,ease:"power2.out"}},{t + .1:.3f});')
        pts = "".join(f'<i class="pt" id="{i}p{k}" style="left:{cx}px;top:{cy}px"></i>' for k in range(22))
        self.h.append(f'<div class="clip cam atras" data-start="{t:.3f}" data-duration=".7" data-track-index="5" style="position:absolute;inset:0;pointer-events:none">{pts}</div>')
        for k in range(22):
            a = 2 * math.pi * k / 22 + (k % 3) * .2; r = 160 + (k * 37) % 140
            self.t(f'tl.fromTo("#{i}p{k}",{{opacity:1,x:0,y:0,scale:1}},{{opacity:0,x:{r * math.cos(a):.0f},y:{r * math.sin(a) * .8:.0f},scale:.3,duration:.6,ease:"power2.out"}},{t:.3f});')

    def dim_fundo(self, t0, t1, op=.33):
        """Escurece só o FUNDO (abaixo da pessoa) de −25 a −40%, rampa de 250 ms (lição 20). Só com N3/N4."""
        i = self.id("df")
        self.h.append(f'<div class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0 + .3:.3f}" data-track-index="1" style="position:absolute;inset:0;z-index:2;pointer-events:none">'
                      f'<div id="{i}" class="dimf"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:{op},duration:.25,ease:"sine.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:.25,ease:"sine.inOut"}},{t1:.3f});')

    # ---------- câmera (lição 24) ----------
    def camera(self, punches=()):
        """Respiração 1,00 → 1,04 em cada plano (entre cortes) + punch-in só nos momentos N3/N4 dados."""
        bordas = [0.0] + [c for c in self.cortes if 0.2 < c < self.dur - .2] + [self.dur]
        for a, b in zip(bordas, bordas[1:]):
            self.t(f'tl.fromTo("#cam",{{scale:1}},{{scale:1.04,duration:{b - a:.3f},ease:"none",immediateRender:false}},{a:.3f});')
        for t, de in punches:
            self.t(f'tl.fromTo("#cam",{{scale:{de}}},{{scale:1.0,duration:.32,ease:"expo.out",immediateRender:false}},{t:.3f});')

    # ---------- 1 legenda (lição 18) ----------
    def blocos(self, palavras):
        """Quebra por sentido: 2–5 palavras, nunca termina em palavra proibida, número fica com a unidade."""
        bl, cur = [], []
        for k, p in enumerate(palavras):
            cur.append(p)
            prox = palavras[k + 1] if k + 1 < len(palavras) else None
            w = _limpa(p["w"])
            pontuacao = re.search(r"[.!?]$", p["w"]) is not None
            virgula = p["w"].endswith(",")
            pausa = prox is not None and prox["a"] - p["b"] > .25
            num = re.fullmatch(r"\d+[x×]?", w) is not None
            pode = w not in PROIBIDAS and not num
            if prox is None or pontuacao:
                bl.append(cur); cur = []; continue
            if len(cur) >= 2 and pode and (virgula or pausa or len(cur) >= 4 or sum(len(x["w"]) for x in cur) > 20):
                bl.append(cur); cur = []
            elif len(cur) >= 5 and pode:
                bl.append(cur); cur = []
        if cur:
            bl.append(cur)
        # junta blocos de 1 palavra no anterior (se couber)
        out = []
        for b in bl:
            if len(b) == 1 and out and len(out[-1]) < 5:
                out[-1] = out[-1] + b
            else:
                out.append(b)
        return out

    def legenda(self, palavras, chaves=(), y=1300):
        bls = self.blocos(palavras)
        chave_na_frase = False
        for g, bl in enumerate(bls):
            a = bl[0]["a"] - .1
            b = (bls[g + 1][0]["a"] - .1) if g + 1 < len(bls) else min(self.dur, bl[-1]["b"] + .5)
            fim_ult = _limpa(bl[-1]["w"])
            self.relatorio_legenda.append((round(a, 2), " ".join(p["w"] for p in bl), fim_ult in PROIBIDAS))
            # chave: no máximo 1 por frase
            for p in bl:
                p["_k"] = (not chave_na_frase) and any(_limpa(p["w"]).startswith(c) for c in chaves)
                chave_na_frase = chave_na_frase or p["_k"]
                if re.search(r"[.!?]$", p["w"]):
                    chave_na_frase = False
            # oculta (some com fade de 100 ms) quando há foco grande
            cortes = [o0 for o0, o1 in self.ocultar if a < o0 < b]
            if any(o0 <= a + .05 < o1 for o0, o1 in self.ocultar):
                continue
            if cortes:
                b = min(cortes)
            if b - a < .25:
                continue
            # 2 linhas equilibradas se for longo
            txt = [re.sub(r"[.,;:]+$", "", p["w"]) for p in bl]
            linhas = [list(range(len(bl)))]
            if sum(len(x) for x in txt) + len(txt) > 22 and len(bl) >= 3:
                melhor = min(range(1, len(bl)), key=lambda c: abs(sum(len(x) for x in txt[:c]) - sum(len(x) for x in txt[c:]) * .9)
                                                     + (100 if _limpa(bl[c - 1]["w"]) in PROIBIDAS else 0))
                linhas = [list(range(melhor)), list(range(melhor, len(bl)))]
            gid = f"g{g}"
            html = "".join('<div class="ln">' + "".join(
                f'<span class="cw{" k" if bl[k]["_k"] else ""}" id="{gid}w{k}">{txt[k]}</span>' for k in ln) + "</div>" for ln in linhas)
            altura = 66 * len(linhas)
            self.h.append(f'<div id="{gid}" class="clip cap" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3" '
                          f'style="top:{y - altura // 2}px">{html}</div>')
            self.t(f'tl.fromTo("#{gid}",{{opacity:0,y:12,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.14,ease:"power2.out"}},{a:.3f});')
            self.t(f'tl.to("#{gid}",{{opacity:0,filter:"blur(6px)",duration:.1,ease:"power1.in"}},{b - .1:.3f});')
            for k, p in enumerate(bl):
                tk = max(a + .02, p["a"] - .03); fim = max(tk + .12, p["b"])
                glow = "0 0 18px rgba(232,207,143,.55)" if p["_k"] else "0 0 14px rgba(255,255,255,.35)"
                base = "0 2px 6px rgba(0,0,0,.8), 0 3px 12px rgba(0,0,0,.65), 0 0 30px rgba(0,0,0,.75), 0 0 54px rgba(0,0,0,.45)"
                self.t(f'tl.fromTo("#{gid}w{k}",{{scale:1}},{{scale:1.08,duration:.09,ease:"power2.out"}},{tk:.3f});')
                self.t(f'tl.to("#{gid}w{k}",{{scale:1,duration:.16,ease:"power2.inOut"}},{tk + .09:.3f});')
                self.t(f'tl.fromTo("#{gid}w{k}",{{textShadow:"{base}, 0 0 0px rgba(0,0,0,0)"}},{{textShadow:"{base}, {glow}",duration:.08}},{tk:.3f});')
                self.t(f'tl.to("#{gid}w{k}",{{textShadow:"{base}, 0 0 0px rgba(0,0,0,0)",duration:.15}},{fim:.3f});')

    # ---------- 2 palavra-tela (atrás da pessoa, no espaço acima da cabeça) ----------
    def palavra(self, linhas, t0, t1, nivel=3, fonte=150, antecipa=.10, atras=True):
        """linhas=[(html, t_fala, cor)] — entra `antecipa` s antes da fala; base do texto encostando no cabelo."""
        i = self.id("pw")
        fundo_txt = self.topo_livre(t0, t1) - 30          # acima do cabelo (atrás da pessoa só nas pontas)
        alt = int(fonte * .98 * len(linhas))
        top = max(SEG_TOPO + 20, fundo_txt - alt)
        ls = "".join(f'<div id="{i}l{k}" style="opacity:0"><span class="sw" style="--c:{c}">{h}</span></div>' for k, (h, _, c) in enumerate(linhas))
        self.camada(f'<div id="{i}" class="big" style="position:absolute;left:0;right:0;top:{top}px;font-size:{fonte}px">{ls}</div>',
                    t0 - antecipa - .05, t1, "atras" if atras else "frente")
        for k, (_, tf, _) in enumerate(linhas):
            self.entra(f"#{i}l{k}", tf - antecipa, dy=24, blur=10, d=.3, ease="power3.out", esc=1.12)
            self.brilho(f"#{i}l{k}", tf - antecipa + .2, nivel)
        if nivel >= 3:
            self.varredura(f"#{i}", t0 + .35)
        self.sai(f"#{i}", t1 - .22)
        self.foco(t0 - antecipa, t1)
        if nivel >= 3:
            self.dim_fundo(t0 - antecipa, t1 - .2, .30)
        self.sfx("whoosh-fast-soft", t0 - antecipa - .05, nivel)
        if nivel >= 3:
            self.sfx("impact-medium-soft", t0 - antecipa + .2, nivel, vol=VOL[nivel] * .6)
        return i

    # ---------- 3 curva dourada com área ----------
    def curva(self, t0, t1, marcadores, nivel=3, dur=.9):
        """Linha dourada 4 px, área em degradê a 15%, marcadores com etiqueta ≥ 34 px — no espaço acima da cabeça."""
        i = self.id("cv")
        base_y = self.topo_livre(t0, t1); top = SEG_TOPO + 60; alt = max(220, base_y - top)
        larg = 860; x0 = 70
        pts = [(0.02, .95), (.2, .82), (.36, .70), (.5, .64), (.66, .42), (.82, .30), (.98, .05)]
        P = [(x * larg, y * alt) for x, y in pts]
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in P)
        area = d + f" L{P[-1][0]:.0f} {alt} L{P[0][0]:.0f} {alt} Z"
        seg = [math.dist(P[k], P[k + 1]) for k in range(len(P) - 1)]; tot = sum(seg)

        def ponto(f):
            r = f * tot
            for k, s in enumerate(seg):
                if r <= s:
                    u = r / s; return P[k][0] + (P[k + 1][0] - P[k][0]) * u, P[k][1] + (P[k + 1][1] - P[k][1]) * u
                r -= s
            return P[-1]
        mk = ""
        for k, (txt, f, tm) in enumerate(marcadores):
            x, y = ponto(f)
            mk += (f'<div id="{i}p{k}" style="position:absolute;left:{x - 12:.0f}px;top:{y - 12:.0f}px;width:24px;height:24px;border-radius:50%;'
                   f'background:{OURO_B};box-shadow:0 0 18px {OURO};opacity:0"></div>'
                   f'<div id="{i}m{k}" class="vidro" style="position:absolute;left:{min(larg - 120, max(120, x)):.0f}px;top:{y - 30:.0f}px;transform:translate(-50%,-100%);'
                   f'padding:10px 22px;font-weight:700;font-size:36px;white-space:nowrap;opacity:0">{txt}</div>')
        self.camada(f'<div style="position:absolute;left:{x0}px;top:{top}px;width:{larg}px;height:{alt}px">'
                    f'<svg viewBox="0 0 {larg} {alt}" style="position:absolute;inset:0;overflow:visible">'
                    f'<defs><linearGradient id="{i}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A45C" stop-opacity=".15"/>'
                    f'<stop offset="1" stop-color="#C9A45C" stop-opacity="0"/></linearGradient>'
                    f'<clipPath id="{i}cp"><rect id="{i}r" x="0" y="-40" width="0" height="{alt + 80}"/></clipPath></defs>'
                    f'<path d="{area}" fill="url(#{i}g)" clip-path="url(#{i}cp)"/>'
                    f'<path id="{i}c" d="{d}" pathLength="1" fill="none" stroke="{OURO_B}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" '
                    f'style="stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 10px rgba(232,207,143,.7))"/></svg>{mk}</div>',
                    t0 - .05, t1, "frente")
        self.t(f'tl.to("#{i}c",{{strokeDashoffset:0,duration:{dur},ease:"power2.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}r",{{attr:{{width:{larg}}},duration:{dur},ease:"power2.inOut"}},{t0:.3f});')
        for k, (_, f, tm) in enumerate(marcadores):
            self.entra(f"#{i}p{k}", tm, dy=0, blur=4, d=.25, ease="back.out(3)", esc=.2)
            self.entra(f"#{i}m{k}", tm, dy=14, blur=6, d=.3, ease="back.out(2)")
            self.sfx("writing-pen-tick", tm, 2)
        self.sai(f"[id^='{i}']", t1 - .25)
        self.foco(t0, t1, oculta_legenda=False)
        self.dim_fundo(t0, t1 - .25, .30)
        self.sfx("whoosh-medium-soft", t0 - .05, nivel)
        return i

    # ---------- 4 odômetro (atrás da pessoa) ----------
    def odometro(self, de, ate, t0, t_pousa, t1, nivel=4, fonte=300, sufixo="", rotulo=""):
        i = self.id("od")
        nums = list(range(de, ate + 1)); n = len(nums) - 1; h = int(fonte * 1.02)
        fundo_txt = self.topo_livre(t0, t1) + 40
        top = max(SEG_TOPO, fundo_txt - h - (60 if rotulo else 0))
        col = "".join(f'<div style="height:{h}px;display:flex;align-items:center;justify-content:center">{x}{sufixo}</div>' for x in nums)
        rot = f'<div id="{i}r" class="rot" style="font-size:44px;opacity:0">{rotulo}</div>' if rotulo else ""
        self.camada(f'<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;flex-direction:column;align-items:center">'
                    f'<div id="{i}" class="big" style="height:{h}px;overflow:hidden;font-size:{fonte}px"><div id="{i}c">{col}</div></div>{rot}</div>',
                    t0 - .05, t1, "atras")
        self.entra(f"#{i}", t0 - .05, dy=30, blur=10, d=.25)
        self.t(f'tl.fromTo("#{i}c",{{y:0}},{{y:{-n * h},duration:{t_pousa - t0:.3f},ease:"power3.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}c",{{filter:"blur(6px)",duration:{(t_pousa - t0) / 2:.3f},yoyo:true,repeat:1,ease:"sine.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}c div:last-child",{{color:"{OURO_B}",duration:.15}},{t_pousa:.3f});')
        self.brilho(f"#{i}", t_pousa, nivel)
        if rotulo:
            self.entra(f"#{i}r", t_pousa + .1, dy=12, blur=6, d=.3)
        if nivel == 4:
            bx = self.caixa(t_pousa)
            self.flash_n4(t_pousa, 540, max(SEG_TOPO + 60, top + h // 2))
        self.sai(f"#{i}", t1 - .22)
        if rotulo:
            self.sai(f"#{i}r", t1 - .22)
        self.foco(t0, t1)
        self.dim_fundo(t0, t1 - .2, .38)
        self.sfx("whoosh-fast-soft", t0 - .05, 3)
        passo = (t_pousa - t0) / max(1, n)
        for k in range(1, n + 1):
            self.sfx("click-button-soft", t0 + k * passo, 2, vol=.1)
        self.sfx("boom-hit-strong" if nivel == 4 else "impact-medium-soft", t_pousa, nivel)
        if nivel == 4:
            self.sfx("shimmer-long-soft", t_pousa + .05, 3)
        return i

    # ---------- 5 lista (máx. 4 itens na tela) ----------
    def lista(self, itens, t1, nivel=2, y=1120, tam=96):
        i = self.id("ls"); larg = tam + 120
        base_x = 70
        cel = "".join(f'<div id="{i}k{k}" style="position:absolute;top:0;width:{larg}px;display:flex;flex-direction:column;align-items:center;opacity:0">'
                      f'<div class="ico" id="{i}c{k}" style="width:{tam}px;height:{tam}px">{svg(ic)}</div><div class="rot">{r}</div></div>'
                      for k, (r, ic, _) in enumerate(itens))
        self.camada(f'<div style="position:absolute;left:0;right:0;top:{y}px">{cel}</div>', itens[0][2] - .12, t1, "frente")
        vis = 4
        for k, (_, _, tm) in enumerate(itens):
            # posição: janela deslizante de 4 lugares centrada na área segura
            def xpos(slot, total):
                tot = min(vis, total); larg_tot = tot * larg; x0 = (SEG_DIR - 30 + 70) / 2 - larg_tot / 2
                return x0 + slot * larg
            ativos = list(range(max(0, k - vis + 1), k + 1))
            for s, j in enumerate(ativos):
                self.t(f'tl.to("#{i}k{j}",{{left:{xpos(s, len(ativos)):.0f},duration:.33,ease:"power3.inOut"}},{tm - .06:.3f});')
            if k - vis >= 0:
                self.sai(f"#{i}k{k - vis}", tm - .06, .2)
            self.t(f'tl.set("#{i}k{k}",{{left:{xpos(len(ativos) - 1, len(ativos)):.0f}}},{tm - .12:.3f});')
            self.entra(f"#{i}k{k}", tm - .06, dy=20, blur=8, d=.33, ease="power3.inOut", esc=1.25)
            self.t(f'tl.to("#{i}c{k}",{{color:"{OURO_B}",borderColor:"rgba(232,207,143,.9)",duration:.15}},{tm - .06:.3f});')
            self.brilho(f"#{i}c{k}", tm - .06, 2)
            if k:
                self.t(f'tl.to("#{i}k{k - 1}",{{opacity:.7,duration:.2}},{tm - .06:.3f});')
                self.t(f'tl.to("#{i}c{k - 1}",{{color:"{BRANCO}",borderColor:"rgba(242,240,234,.6)",filter:"drop-shadow(0 0 0px rgba(0,0,0,0))",duration:.2}},{tm - .06:.3f});')
            self.sfx("writing-pen-tick", tm - .05, nivel)
        for k in range(max(0, len(itens) - vis), len(itens)):
            self.sai(f"#{i}k{k}", t1 - .22)
        self.foco(itens[0][2] - .15, t1)
        return i

    # ---------- 6 negação ----------
    def negacao(self, palavra, t0, t_risca, t_cai, t1, nivel=2, y=None):
        i = self.id("ng")
        y = y if y is not None else max(SEG_TOPO + 30, self.topo_livre(t0, t1) - 170)
        self.camada(f'<div style="position:absolute;left:0;right:0;top:{y}px;display:flex;justify-content:center">'
                    f'<div id="{i}" class="vidro" style="position:relative;padding:18px 44px;font-weight:900;font-size:84px;letter-spacing:-.03em">{palavra}'
                    f'<span id="{i}l" style="position:absolute;left:30px;right:30px;top:50%;height:12px;margin-top:-6px;border-radius:6px;background:{VERM};transform:scaleX(0);transform-origin:0 50%"></span></div></div>',
                    t0 - .05, t1, "frente")
        self.entra(f"#{i}", t0, dy=20, blur=8, d=.3)
        self.t(f'tl.to("#{i}l",{{scaleX:1,duration:.15,ease:"power2.out"}},{t_risca:.3f});')
        self.t(f'tl.to("#{i}",{{y:620,x:140,rotation:24,opacity:0,filter:"blur(4px)",duration:.6,ease:"power2.in"}},{t_cai:.3f});')
        self.sfx("writing-pen-tick", t_risca, 3, vol=.3)
        self.sfx("swish-medium", t_cai, nivel)
        self.foco(t0, t1, oculta_legenda=False)
        return i

    # ---------- 7 luz dourada pela borda (virada) ----------
    def luz(self, t, dur=.4, intensidade=.30):
        """Entra pela borda oposta ao rosto, 25–35%, screen, 400 ms (lição 22). Nunca sobre o rosto."""
        i = self.id("lz")
        bx = self.caixa(t, t + dur); lado = "right" if (bx[0] + bx[2]) / 2 < W / 2 else "left"
        larg = max(180, (W - bx[2]) if lado == "right" else bx[0]) - 20
        grad = "270deg" if lado == "right" else "90deg"
        self.h.append(f'<div class="clip" data-start="{t - .02:.3f}" data-duration="{dur + .1:.3f}" data-track-index="5" style="position:absolute;inset:0;z-index:12;pointer-events:none">'
                      f'<div id="{i}" style="position:absolute;top:0;bottom:0;{lado}:0;width:{larg}px;mix-blend-mode:screen;opacity:0;'
                      f'background:linear-gradient({grad},rgba(232,207,143,1) 0%,rgba(201,164,92,.5) 45%,rgba(201,164,92,0) 100%)"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:{intensidade},duration:{dur * .4:.3f},ease:"power2.out"}},{t:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:{dur * .6:.3f},ease:"power2.in"}},{t + dur * .4:.3f});')
        self.sfx("whoosh-medium-soft", t - .27, 3)
        self.sfx("shimmer-short-bright", t + .1, 2)

    # ---------- 8 órbita 3D (atrás da pessoa, acima da cabeça) ----------
    def orbita(self, centro, icones, t0, t1, raio=360, giro=.18):
        """Anel em 3D (rotateX 65°) com espessura e degradê (claro na frente), ícones com profundidade;
        giro contínuo lento que acelera 300 ms quando entra um item. Atrás da pessoa."""
        i = self.id("ob"); n = len(icones)
        cy = max(SEG_TOPO + 150, self.topo_livre(t0, t1) - 130); cx = W / 2
        # ângulo acumulado: base lenta + aceleração de 300 ms em cada entrada (calculado aqui, render faz seek)
        def ang(tt):
            a = giro * 2 * math.pi * (tt - t0)
            for (_, te) in icones:
                if tt > te:
                    a += math.pi / 3 * min(1, (tt - te) / .3) ** .5
            return a
        html = [f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;perspective:1100px">',
                f'<div id="{i}a" style="position:absolute;left:{cx - raio:.0f}px;top:{cy - raio:.0f}px;width:{2 * raio}px;height:{2 * raio}px;'
                f'transform:rotateX(65deg);border-radius:50%;opacity:0;'
                f'background:radial-gradient(circle,rgba(0,0,0,0) 64%,rgba(232,207,143,.0) 64%,rgba(232,207,143,.85) 67.5%,rgba(201,164,92,.35) 71%,rgba(0,0,0,0) 73%);'
                f'-webkit-mask:linear-gradient(0deg,#000 0%,#000 45%,rgba(0,0,0,.25) 75%,rgba(0,0,0,.08) 100%);mask:linear-gradient(0deg,#000 0%,#000 45%,rgba(0,0,0,.25) 75%,rgba(0,0,0,.08) 100%)"></div>',
                f'<div id="{i}c" class="big" style="position:absolute;left:0;right:0;top:{cy - 46:.0f}px;font-size:76px;opacity:0;z-index:50">{centro}</div>']
        js = []
        for k, (ic, te) in enumerate(icones):
            a0 = 2 * math.pi * k / n; kf = []
            for s in range(0, int((t1 - te) * 30) + 1):
                tt = te + s / 30; a = a0 + ang(tt)
                z = math.sin(a); x = cx + raio * math.cos(a); y = cy + raio * math.cos(math.radians(65)) * z
                esc = .72 + .38 * (z + 1) / 2; bl = (1 - (z + 1) / 2) * 3.5; op = .45 + .55 * (z + 1) / 2
                kf.append(f'{{left:{x - 56:.0f},top:{y - 56:.0f},scale:{esc:.3f},opacity:{op:.2f},filter:"blur({bl:.1f}px)",zIndex:{int(60 + 40 * z)},duration:{1 / 30:.4f},ease:"none"}}')
            html.append(f'<div id="{i}k{k}" class="ico" style="position:absolute;width:112px;height:112px;opacity:0;color:{OURO_B};border-color:rgba(232,207,143,.7)">{svg(ic)}</div>')
            js.append(f'tl.to("#{i}k{k}",{{keyframes:[{",".join(kf)}]}},{te:.3f});')
            self.sfx("pop-small-in", te, 2)
        html.append("</div>")
        self.camada("".join(html), t0 - .05, t1, "atras")
        self.t(f'tl.fromTo("#{i}a",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.33,ease:"power3.inOut"}},{t0:.3f});')
        self.entra(f"#{i}c", t0 + .05, dy=16, blur=8, d=.33, esc=.9)
        self.brilho(f"#{i}c", t0 + .2, 3)
        for s in js:
            self.t(s)
        self.sai(f"#{i}a", t1 - .3, .28); self.sai(f"#{i}c", t1 - .3, .28)
        for k in range(n):
            self.sai(f"#{i}k{k}", t1 - .3, .28)
        self.foco(t0, t1, oculta_legenda=False)
        self.dim_fundo(t0, t1 - .25, .35)
        self.sfx("whoosh-medium-soft", t0 - .05, 3); self.sfx("shimmer-medium-soft", t0 + .1, 3)
        return i

    # ---------- 9 painel de vidro (só com a legenda escondida) ----------
    def painel(self, texto, t0, t1, nivel=2, y=1080, dur_digita=.9):
        i = self.id("pv")
        cs = "".join(" " if ch == " " else f'<span id="{i}t{k}" style="opacity:0">{ch}</span>' for k, ch in enumerate(texto))
        self.camada(f'<div style="position:absolute;left:70px;top:{y}px;width:{SEG_DIR - 70}px;perspective:1300px">'
                    f'<div id="{i}" class="vidro" style="position:relative;padding:34px 44px 40px;transform-origin:50% 100%">'
                    f'<div style="display:flex;gap:12px;margin-bottom:18px"><i style="width:13px;height:13px;border-radius:50%;background:rgba(242,240,234,.22)"></i>'
                    f'<i style="width:13px;height:13px;border-radius:50%;background:rgba(242,240,234,.22)"></i><i style="width:13px;height:13px;border-radius:50%;background:rgba(242,240,234,.22)"></i></div>'
                    f'<div style="font-weight:900;font-size:66px;line-height:1.08;letter-spacing:-.02em">{cs}<span id="{i}cur" style="display:inline-block;width:5px;height:62px;'
                    f'background:{OURO_B};vertical-align:-8px;margin-left:6px;box-shadow:0 0 10px {OURO}"></span></div></div></div>', t0 - .05, t1, "frente")
        self.t(f'tl.fromTo("#{i}",{{opacity:0,y:340,rotationX:-34,filter:"blur(8px)"}},{{opacity:1,y:0,rotationX:-6,filter:"blur(0px)",duration:.55,ease:"power3.out"}},{t0:.3f});')
        td = t0 + .4; passo = dur_digita / len(texto)
        for k, ch in enumerate(texto):
            tk = td + k * passo
            if ch == " ":
                continue
            self.t(f'tl.fromTo("#{i}t{k}",{{opacity:0,color:"{OURO_B}"}},{{opacity:1,duration:.03}},{tk:.3f});')
            self.t(f'tl.to("#{i}t{k}",{{color:"{BRANCO}",duration:.3}},{tk + .1:.3f});')
            if True:
                self.sfx("keyboard-letter-soft", tk, 2, vol=.08)
        piscas = int((t1 - (td + dur_digita)) / .5)
        if piscas > 0:
            self.t(f'tl.to("#{i}cur",{{opacity:0,duration:.25,yoyo:true,repeat:{piscas * 2 - 1},ease:"steps(1)"}},{td + dur_digita:.3f});')
        self.sai(f"#{i}", t1 - .24)
        self.foco(t0, t1)
        self.sfx("whoosh-medium-soft", t0 - .05, nivel)
        return i

    # ---------- 11 troca de fundo/luz junto com o argumento (só no FUNDO, a pessoa fica intacta) ----------
    def fundo(self, t0, t1, modo="ouro"):
        """'frio' = fundo −25% (fase do problema); 'ouro' = luz dourada suave subindo do canto oposto ao rosto (solução)."""
        i = self.id("fd")
        if modo == "frio":
            estilo = "background:#050505"; alvo = .25
        else:
            bx = self.caixa(t0, min(t1, t0 + 2)); canto = "85% 95%" if (bx[0] + bx[2]) / 2 < W / 2 else "15% 95%"
            estilo = f"background:radial-gradient(900px 1000px at {canto},rgba(201,164,92,.55),rgba(201,164,92,0) 70%);mix-blend-mode:screen"; alvo = .5
        self.h.append(f'<div class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="1" style="position:absolute;inset:0;z-index:2;pointer-events:none">'
                      f'<div id="{i}" style="position:absolute;inset:0;{estilo};opacity:0"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:{alvo},duration:.6,ease:"sine.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:.5,ease:"sine.inOut"}},{t1 - .5:.3f});')
        self.sfx("whoosh-slow-soft", t0, 2)

    # ---------- 12 virada: escurece para 30%, voz continua, música e efeitos param ----------
    def virada(self, t0, dur=.35):
        i = self.id("vr")
        self.h.append(f'<div class="clip" data-start="{t0:.3f}" data-duration="{dur + .2:.3f}" data-track-index="6" style="position:absolute;inset:0;z-index:25;pointer-events:none">'
                      f'<div id="{i}" style="position:absolute;inset:0;background:#050505;opacity:0"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:.7,duration:.08,ease:"power1.in"}},{t0:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:.12,ease:"power1.out"}},{t0 + dur:.3f});')
        self.mudos_musica.append((t0, t0 + dur))
        self.dims.append((t0, t0 + dur + .12))
        self.sfx("impact-deep-hard", t0 + dur, 4)

    # ---------- escrita ----------
    def escrever(self, pasta, base_mp4, pessoa_webm, modo_portao=False, preto_mp4=None):
        a = os.path.join(pasta, "assets"); os.makedirs(os.path.join(a, "sfx"), exist_ok=True)
        shutil.copy(preto_mp4 if modo_portao else base_mp4, os.path.join(a, "base.mp4")); shutil.copy(pessoa_webm, os.path.join(a, "pessoa.webm"))
        shutil.copy(GSAP, os.path.join(a, "gsap.min.js"))
        for f in ("Inter-Black.otf", "Inter-Bold.otf", "Inter-BlackItalic.otf"):
            shutil.copy(os.path.join(FONTES, f), os.path.join(a, f))
        for nome in self.sfx_usados:
            for raiz, _, arqs in os.walk(SFX_DIR):
                if nome + ".wav" in arqs:
                    shutil.copy(os.path.join(raiz, nome + ".wav"), os.path.join(a, "sfx", nome + ".wav")); break
        extra = ""
        if modo_portao:   # base invisível, pessoa vira silhueta preta: só sobra o que está POR CIMA do rosto
            extra = "#base{visibility:hidden} #pessoa{filter:brightness(0)} .grao{display:none} .dimf{display:none}"
        html = f"""<!doctype html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}{extra}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.dur:.3f}" data-width="1080" data-height="1920" data-fps="30">
<div id="cam">
<video id="base" class="clip v" src="assets/base.mp4" data-start="0" data-duration="{self.dur:.3f}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
{chr(10).join(x for x in self.h if ' atras"' in x or 'z-index:2;' in x)}
<video id="pessoa" class="clip v" src="assets/pessoa.webm" data-start="0" data-duration="{self.dur:.3f}" data-track-index="8" data-has-audio="false" playsinline muted style="z-index:4"></video>
</div>
{chr(10).join(x for x in self.h if not (' atras"' in x or 'z-index:2;' in x))}
<div class="grao"></div>
{"" if modo_portao else chr(10).join(self.aud)}
</div>
<script>
const tl = gsap.timeline({{paused:true}});
{chr(10).join(self.js)}
window.__timelines["main"] = tl;
</script></body></html>"""
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(html)
