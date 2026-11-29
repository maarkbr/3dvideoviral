"""Biblioteca de componentes DARK RICO (manual §5A) para os cortes.
Uso:
    import sys; sys.path.insert(0, r"C:\\Cortes\\marca\\componentes")
    from marca import Cena
    c = Cena(duracao)
    c.karaoke(palavras, chaves=("ideia",))          # palavras = [{"w","a","b"}] em tempo do vídeo editado
    c.palavra_tela([("30 anos", 9.35)], 9.3, 10.6)
    ...
    c.escrever(pasta_hyperframes, base_mp4)            # depois: render do HyperFrames
Todos os componentes já colocam o seu som (sfx-kit, CC0) no tempo certo.
Curvas medidas (PADRAO-GERAL): NASCER = cubic-bezier(0.45,0,0.2,1) em 333 ms; VIAGEM = cubic-bezier(0.55,0,0.25,1) em 1,2–1,4 s.
"""
import math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hf3 import Comp3, CHECK_SVG  # noqa: E402  (base: legenda karaokê, dim, palavra-tela, risca, placar, fontes)
from hf import ICONES  # noqa: E402

OURO, OURO_B, BRANCO, CINZA, VERMELHO = "#C9A45C", "#E8CF8F", "#F2F0EA", "#9A9AA0", "#B3261E"
EASE_NASCER = "power3.inOut"            # aproximação da curva medida (0.45,0,0.2,1)
EASE_VIAGEM = "power2.inOut"            # aproximação da curva medida (0.55,0,0.25,1)
LINHA = 'fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
ICON = {   # ícones em traço fino (24x24), cor via currentColor
    "alvo": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    "x": '<path d="M6 6 L18 18 M18 6 L6 18"/>',
    "livro": '<path d="M4 5 C7 4 10 4 12 6 C14 4 17 4 20 5 V19 C17 18 14 18 12 20 C10 18 7 18 4 19 Z M12 6 V20"/>',
    "raio": '<path d="M13 2 L5 14 H11 L10 22 L19 9 H13 Z"/>',
    "sobe": '<path d="M4 18 L10 12 L14 15 L20 7 M15 7 H20 V12"/>',
    "pessoa": '<circle cx="12" cy="7.5" r="3.5"/><path d="M5 21 C5 16 8.5 14 12 14 C15.5 14 19 16 19 21"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7 V12 L15.5 14"/>',
    "check": '<path d="M5 12.5 L10 17 L19 7"/>',
    "estrela": '<path d="M12 3 L14.6 9 L21 9.5 L16 13.6 L17.6 20 L12 16.6 L6.4 20 L8 13.6 L3 9.5 L9.4 9 Z"/>',
    "chave": '<circle cx="8" cy="12" r="4"/><path d="M12 12 H21 M18 12 V15 M15.5 12 V14"/>',
}

CSS_MARCA = """
.ico{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;
 background:rgba(17,18,20,.82);border:2px solid rgba(232,207,143,.45);box-shadow:0 14px 34px rgba(0,0,0,.55);
 -webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);color:#E8CF8F}
.ico svg{width:56%;height:56%}
.ico.on{box-shadow:0 0 0 2px rgba(232,207,143,.9),0 0 28px rgba(201,164,92,.55),0 14px 34px rgba(0,0,0,.55)}
.rot{font-family:"Inter";font-weight:800;font-size:36px;white-space:nowrap;letter-spacing:.02em;color:#F2F0EA;text-align:center;margin-top:12px;
 text-shadow:0 4px 14px rgba(0,0,0,.6)}
.odo{height:var(--h);overflow:hidden;font-weight:900;color:#F2F0EA;letter-spacing:-.04em;line-height:1;text-align:center}
.odo .col{display:flex;flex-direction:column;align-items:center}
.odo .col div{height:var(--h);display:flex;align-items:center;justify-content:center}
.luz{position:absolute;top:-10%;bottom:-10%;width:70%;left:-80%;
 background:linear-gradient(100deg,rgba(201,164,92,0) 0%,rgba(232,207,143,.55) 45%,rgba(255,244,218,.75) 50%,rgba(232,207,143,.5) 55%,rgba(201,164,92,0) 100%);
 mix-blend-mode:screen;filter:blur(30px);transform:skewX(-12deg)}
.fundo-ouro{position:absolute;inset:0;background:radial-gradient(900px 900px at 15% 90%,rgba(201,164,92,.30),rgba(201,164,92,0) 70%);opacity:0;mix-blend-mode:screen}
.fundo-frio{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,5,5,.55),rgba(17,18,20,.35));opacity:0}
.vidro{position:absolute;border-radius:40px;background:rgba(17,18,20,.72);border:1px solid rgba(255,255,255,.10);
 box-shadow:0 40px 120px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.08);-webkit-backdrop-filter:blur(22px);backdrop-filter:blur(22px)}
.vidro .bar{position:absolute;left:38px;top:30px;display:flex;gap:12px}
.vidro .bar i{width:13px;height:13px;border-radius:50%;background:rgba(242,240,234,.22)}
.vidro .txt{position:absolute;left:50px;right:50px;top:96px;font-weight:800;font-size:64px;letter-spacing:-.02em;line-height:1.1;color:#F2F0EA}
.vidro .cur{display:inline-block;width:5px;height:60px;background:#E8CF8F;vertical-align:-8px;margin-left:5px;box-shadow:0 0 10px #C9A45C}
"""


def _svg(nome, cor="currentColor"):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICON[nome]}</svg>')


class Cena(Comp3):
    """Uma composição 1080×1920 com os componentes da marca. Herda karaokê, palavra-tela, risca, placar e checks do hf3."""

    def __init__(self, dur):
        super().__init__(dur)
        self.mudos = []          # janelas (s) em que toda a mixagem fica em silêncio (componente 12)

    # 1 ---------- legenda karaokê (identidade.md) ----------
    def karaoke(self, palavras, chaves=(), ocultar=(), fim_fala=None):
        """N1. Não faladas a 55%, falada a 100%, 1 palavra dourada por frase. Ver Comp3.legenda."""
        self.legenda(palavras, chaves, ocultar=ocultar, fim_fala=fim_fala)

    # 2 ---------- palavra-tela ----------
    def palavra(self, linhas, t0, t1, antecipa=0.10, top=560, fonte=170, impacto=False):
        """N2–N3. Palavra gigante sobre o criador escurecido. linhas=[(html, t_da_fala)]; cada linha entra `antecipa` s antes."""
        self.palavra_tela([(h, t - antecipa) for h, t in linhas], t0 - antecipa, t1, top=top, fonte=fonte, impacto=impacto)

    # 3 ---------- curva dourada que sobe com marcadores ----------
    def curva(self, t0, t1, marcadores, top=380, largura=900, altura=520, dur=1.0):
        """N3. Linha dourada que se desenha subindo; marcadores=[(texto, fração 0–1 do caminho, t)] pulam no seu tempo."""
        i = self.id("cv")
        # caminho em degraus suaves (pontos de controle fixos); amostragem em Python para posicionar os marcadores
        pts = [(0.03, 0.92), (0.22, 0.80), (0.38, 0.62), (0.52, 0.58), (0.68, 0.36), (0.82, 0.30), (0.97, 0.06)]
        P = [(x * largura, y * altura) for x, y in pts]
        d = f"M{P[0][0]:.0f} {P[0][1]:.0f} " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in P[1:])
        seg = [math.dist(P[k], P[k + 1]) for k in range(len(P) - 1)]; tot = sum(seg)

        def ponto(f):
            alvo = f * tot
            for k, s in enumerate(seg):
                if alvo <= s:
                    r = alvo / s
                    return P[k][0] + (P[k + 1][0] - P[k][0]) * r, P[k][1] + (P[k + 1][1] - P[k][1]) * r
                alvo -= s
            return P[-1]
        mk = []
        for k, (txt, f, tm) in enumerate(marcadores):
            x, y = ponto(f)
            mk.append(f'<div id="{i}m{k}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-130%);opacity:0">'
                      f'<div class="pill" style="font-size:40px;padding:12px 24px;white-space:nowrap">{txt}</div></div>'
                      f'<div id="{i}p{k}" style="position:absolute;left:{x - 9:.0f}px;top:{y - 9:.0f}px;width:18px;height:18px;border-radius:50%;'
                      f'background:{OURO_B};box-shadow:0 0 16px {OURO};opacity:0"></div>')
        self.clip(f'<div style="position:relative;width:{largura}px;height:{altura}px">'
                  f'<svg viewBox="0 0 {largura} {altura}" style="position:absolute;inset:0;overflow:visible">'
                  f'<path id="{i}c" d="{d}" pathLength="1" fill="none" stroke="{OURO_B}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" '
                  f'style="stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 12px rgba(232,207,143,.75))"/></svg>{"".join(mk)}</div>',
                  t0 - 0.05, t1, top, z=8)
        self.dim(t0 - 0.05, t1 - 0.1, op=0.8)
        self.t(f'tl.to("#{i}c",{{strokeDashoffset:0,duration:{dur},ease:"{EASE_VIAGEM}"}},{t0:.3f});')
        for k, (_, f, tm) in enumerate(marcadores):
            self.t(f'tl.fromTo("#{i}p{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(3)"}},{tm:.3f});')
            self.t(f'tl.fromTo("#{i}m{k}",{{opacity:0,scale:.6,y:10}},{{opacity:1,scale:1,y:0,duration:.3,ease:"back.out(2)"}},{tm:.3f});')
            self.sfx("writing-pen-tick", tm, 0.45)
        self.t(f'tl.to("#{i}c",{{opacity:0,duration:.22}},{t1 - 0.25:.3f});')
        for k in range(len(marcadores)):
            self.t(f'tl.to(["#{i}m{k}","#{i}p{k}"],{{opacity:0,duration:.22}},{t1 - 0.25:.3f});')
        self.sfx("riser-1s-soft", t0 - 0.05, 0.3)
        self.sfx("shimmer-short-soft", t0 + dur - 0.05, 0.35)
        return i

    # 4 ---------- odômetro ----------
    def odometro(self, de, ate, t0, t_pousa, t1, top=520, fonte=220, prefixo="", sufixo="", rotulo=""):
        """N3. Número rola de `de` até `ate` (inteiros) e pousa em dourado no tempo da fala (t_pousa)."""
        i = self.id("od"); h = int(fonte * 1.05)
        nums = list(range(de, ate + 1)) if ate >= de else list(range(de, ate - 1, -1))
        col = "".join(f"<div>{prefixo}{n}{sufixo}</div>" for n in nums)
        rot = f'<div class="rot" style="font-size:44px;margin-top:6px">{rotulo}</div>' if rotulo else ""
        self.clip(f'<div><div class="odo" style="--h:{h}px;font-size:{fonte}px"><div class="col" id="{i}c">{col}</div></div>{rot}</div>',
                  t0 - 0.05, t1, top, z=9)
        self.dim(t0 - 0.05, t1 - 0.1, op=0.85)
        n = len(nums) - 1
        self.t(f'tl.fromTo("#{i}c",{{y:0}},{{y:{-n * h},duration:{max(0.3, t_pousa - t0):.3f},ease:"power3.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}c",{{filter:"blur(5px)",duration:{max(0.15, (t_pousa - t0) / 2):.3f},yoyo:true,repeat:1,ease:"sine.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}c div:last-child",{{color:"{OURO_B}",textShadow:"0 0 28px rgba(201,164,92,.65)",duration:.2}},{t_pousa:.3f});')
        self.t(f'tl.fromTo("#{i}c",{{scale:1}},{{scale:1.05,duration:.12,yoyo:true,repeat:1,ease:"sine.out"}},{t_pousa:.3f});')
        self.sai(f"#{i}c", t1 - 0.24, 0.22)
        self.sfx("whoosh-fast-soft", t0 - 0.05, 0.35)
        passo = (t_pousa - t0) / max(1, n)
        for k in range(1, n + 1):          # cliques acompanhando cada número
            self.sfx("click-button-soft", t0 + k * passo, 0.22)
        self.sfx("impact-medium-soft", t_pousa, 0.45)
        return i

    # 5 ---------- lista: um ícone por item, formando placar ----------
    def lista(self, itens, t1, top=1040, tam=150):
        """N3. itens=[(rótulo, ícone, t_sílaba_tônica)]. Cada item acende no centro do seu lugar; os anteriores ficam
        a 55% (o placar vai se formando)."""
        i = self.id("ls")
        self.dim(itens[0][2] - 0.15, t1 - 0.1, op=0.7)
        cel = "".join(f'<div id="{i}k{k}" style="display:flex;flex-direction:column;align-items:center;width:{tam + 44}px;opacity:0">'
                      f'<div class="ico" id="{i}c{k}" style="width:{tam}px;height:{tam}px">{_svg(ic)}</div><div class="rot">{r}</div></div>'
                      for k, (r, ic, _) in enumerate(itens))
        self.clip(f'<div style="display:flex;gap:0;justify-content:center;flex-wrap:nowrap">{cel}</div>', itens[0][2] - 0.1, t1, top, z=8)
        for k, (_, _, tm) in enumerate(itens):
            self.t(f'tl.fromTo("#{i}k{k}",{{opacity:0,scale:1.35,y:20}},{{opacity:1,scale:1,y:0,duration:.33,ease:"{EASE_NASCER}"}},{tm - 0.06:.3f});')
            self.t(f'tl.fromTo("#{i}c{k}",{{boxShadow:"0 0 0 0px rgba(232,207,143,0),0 0 0px rgba(201,164,92,0)"}},{{boxShadow:"0 0 0 2px rgba(232,207,143,.9),0 0 28px rgba(201,164,92,.55)",duration:.25}},{tm - 0.06:.3f});')
            if k:
                self.t(f'tl.to("#{i}k{k - 1}",{{opacity:.7,duration:.2}},{tm - 0.06:.3f});')
                self.t(f'tl.to("#{i}c{k - 1}",{{boxShadow:"0 0 0 0px rgba(232,207,143,0),0 0 0px rgba(201,164,92,0)",duration:.25}},{tm - 0.06:.3f});')
            self.sfx("writing-pen-tick", tm - 0.04, 0.4)
        self.sai(f"#{i}k{len(itens) - 1}", t1 - 0.25)
        for k in range(len(itens) - 1):
            self.sai(f"#{i}k{k}", t1 - 0.25)
        return i

    # 6 ---------- negação ----------
    def negacao(self, html, t0, t_risca, t_cai, t1, top=300, fonte=110, resto=None):
        """N2. Palavra em vidro escuro, riscada em vermelho escuro (erro/perda) e que cai. resto = o que fica no lugar."""
        return self.risca_cai(html, t0, t_risca, t_cai, t1, top, fonte=fonte, resto=resto)

    # 7 ---------- vazamento de luz dourada (virada) ----------
    def luz(self, t, dur=0.55):
        """N3. Faixa de luz dourada atravessa o quadro na virada do argumento; riser 8 quadros antes."""
        i = self.id("lz")
        self.h.append(f'<div id="{i}w" class="clip" data-start="{t - 0.02:.3f}" data-duration="{dur + 0.1:.3f}" data-track-index="5" '
                      f'style="position:absolute;inset:0;z-index:15;overflow:hidden;pointer-events:none"><div id="{i}" class="luz"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{left:"-80%"}},{{left:"120%",duration:{dur},ease:"power2.inOut"}},{t:.3f});')
        self.sfx("whoosh-medium-soft", t - 0.27, 0.35)
        self.sfx("shimmer-short-bright", t + dur * 0.4, 0.3)
        return i

    # 8 ---------- órbita 3D de ícones (N4) ----------
    def orbita(self, centro_html, icones, t0, t1, top=430, raio=410, giro=0.55):
        """N4. Conceito no centro; ícones=[(ícone, t_entrada)] entram na órbita e giram em parallax (frente maior e nítida,
        trás menor e desfocada). Posições calculadas aqui (render faz seek quadro a quadro)."""
        i = self.id("ob"); n = len(icones); W = 1080; cy = 300
        html = [f'<div id="{i}" style="position:relative;width:{W}px;height:620px">',
                f'<div id="{i}e" style="position:absolute;left:{W / 2 - raio:.0f}px;top:{cy - raio * .32:.0f}px;width:{2 * raio}px;height:{raio * .64:.0f}px;'
                f'border-radius:50%;border:3px solid rgba(232,207,143,.7);box-shadow:0 0 26px rgba(201,164,92,.55),inset 0 0 26px rgba(201,164,92,.25);opacity:0"></div>',
                f'<div id="{i}c" style="position:absolute;left:0;right:0;top:{cy - 95}px;text-align:center;opacity:0;z-index:200">{centro_html}</div>']
        js = [f'tl.fromTo("#{i}e",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"{EASE_NASCER}"}},{t0:.3f});',
              f'tl.fromTo("#{i}c",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.8)"}},{t0:.3f});']
        for k, (ic, te) in enumerate(icones):
            a0 = 2 * math.pi * k / n
            kf = []
            for s in range(0, int((t1 - te) * 20) + 1):            # 20 quadros-chave por segundo
                tt = s / 20; a = a0 + giro * (te - t0 + tt) * 2 * math.pi / 3
                z = math.sin(a)                                     # +1 frente, −1 trás
                x = W / 2 + raio * math.cos(a) - 70; y = cy + raio * .32 * z - 70
                kf.append(f'{{left:{x:.0f},top:{y:.0f},scale:{0.75 + 0.35 * (z + 1) / 2:.3f},filter:"blur({(1 - (z + 1) / 2) * 3:.1f}px)",'
                          f'zIndex:{int(60 + 40 * z)},duration:.05,ease:"none"}}')
            html.append(f'<div id="{i}k{k}" class="ico on" style="position:absolute;width:140px;height:140px;opacity:0">{_svg(ic)}</div>')
            js.append(f'tl.set("#{i}k{k}",{{opacity:1}},{te:.3f});')
            js.append(f'tl.fromTo("#{i}k{k}",{{opacity:0}},{{opacity:1,duration:.2}},{te:.3f});')
            js.append(f'tl.to("#{i}k{k}",{{keyframes:[{",".join(kf)}]}},{te:.3f});')
            self.sfx("pop-small-in", te, 0.35)
        html.append("</div>")
        self.clip("".join(html), t0 - 0.05, t1, top, z=9)
        self.dim(t0 - 0.05, t1 - 0.1, op=0.9)
        for s in js:
            self.t(s)
        self.sai(f"#{i}", t1 - 0.3, 0.28)
        self.sfx("shimmer-medium-soft", t0, 0.3)
        return i

    # 9 ---------- painel de vidro com texto digitado ----------
    def painel(self, texto, t0, t1, top=1020, chave=None, dur_digita=0.6):
        """N2–N3. Painel de vidro escuro sobe em perspectiva; o texto é digitado (dourado → branco quente)."""
        i = self.id("pv")
        cs = "".join(f'<span id="{i}t{k}" style="opacity:0">{"&nbsp;" if ch == " " else ch}</span>' for k, ch in enumerate(texto))
        self.clip(f'<div style="perspective:1400px;width:920px;height:260px;position:relative">'
                  f'<div id="{i}" class="vidro" style="inset:0;transform-origin:50% 100%"><div class="bar"><i></i><i></i><i></i></div>'
                  f'<div class="txt">{cs}<span class="cur" id="{i}cur"></span></div></div></div>', t0 - 0.05, t1, top, z=9)
        self.t(f'tl.fromTo("#{i}",{{opacity:0,y:420,rotationX:-38}},{{opacity:1,y:0,rotationX:-8,duration:.55,ease:"power3.out"}},{t0:.3f});')
        td = t0 + 0.35; passo = dur_digita / max(1, len(texto))
        for k, ch in enumerate(texto):
            tk = td + k * passo
            self.t(f'tl.fromTo("#{i}t{k}",{{opacity:0,color:"{OURO_B}"}},{{opacity:1,duration:.03}},{tk:.3f});')
            self.t(f'tl.to("#{i}t{k}",{{color:"{BRANCO}",duration:.3}},{tk + .1:.3f});')
            if ch != " " and k % 2 == 0:
                self.sfx("keyboard-letter-soft", tk, 0.22)
        self.t(f'tl.to("#{i}cur",{{opacity:.15,duration:.18,yoyo:true,repeat:5,ease:"steps(1)"}},{td + dur_digita:.3f});')
        self.sai(f"#{i}", t1 - 0.26, 0.24)
        self.sfx("whoosh-medium-soft", t0 - 0.05, 0.35)
        return i

    # 10 ---------- câmera ----------
    def punch(self, t, de=1.12, dur=0.32, som=True):
        """N1–N2. Punch-in seco: a imagem do criador começa mais próxima e assenta."""
        self.t(f'tl.fromTo("#cam-shift",{{scale:{de}}},{{scale:1,duration:{dur},ease:"expo.out",immediateRender:false}},{t:.3f});')
        if som:
            self.sfx("boom-hit-soft", t, 0.25)

    def respiro(self, t0, t1, ate=1.06):
        """N1. Push-in lento e contínuo (câmera viva), volta ao normal num corte."""
        self.zoom_cam(t0, ate, t1 - t0)

    # 11 ---------- troca de fundo / luz junto com o argumento ----------
    def fundo(self, t0, t1, modo="ouro"):
        """N1–N2. 'ouro' = luz dourada sobe de um canto (promessa, virada boa); 'frio' = escurece e esfria (problema)."""
        i = self.id("fd")
        cls = "fundo-ouro" if modo == "ouro" else "fundo-frio"
        self.h.append(f'<div id="{i}w" class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="1" '
                      f'style="position:absolute;inset:0;z-index:4;pointer-events:none"><div id="{i}" class="{cls}"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.6,ease:"sine.inOut"}},{t0:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:.5,ease:"sine.inOut"}},{t1 - 0.5:.3f});')
        self.sfx("whoosh-slow-soft", t0, 0.2)
        return i

    # 12 ---------- silêncio + corte antes do clímax ----------
    def silencio(self, t0, t1):
        """N3 (preparação). Escurece em 150 ms e TODA a mixagem fica muda de t0 a t1 (registrado em self.mudos);
        em t1 o quadro volta com corte seco e um impacto."""
        i = self.id("sl")
        self.h.append(f'<div id="{i}w" class="clip" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="6" '
                      f'style="position:absolute;inset:0;z-index:40;pointer-events:none"><div id="{i}" style="position:absolute;inset:0;background:#050505;opacity:0"></div></div>')
        self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:.92,duration:.15,ease:"power1.in"}},{t0:.3f});')
        self.mudos.append((t0 + 0.12, t1 - 1 / 30))
        self.sfx("impact-deep-hard", t1, 0.45)
        return i

    def escrever(self, pasta, base_mp4):
        super().escrever(pasta, base_mp4)
        p = os.path.join(pasta, "index.html")
        html = open(p, encoding="utf-8").read().replace("</style>", CSS_MARCA + "</style>", 1)
        open(p, "w", encoding="utf-8").write(html)


def filtro_mudos(mudos):
    """Filtro de áudio do FFmpeg que zera a mixagem nas janelas de silêncio (componente 12)."""
    if not mudos:
        return "anull"
    return ",".join(f"volume=enable='between(t,{a:.3f},{b:.3f})':volume=0" for a, b in mudos)
