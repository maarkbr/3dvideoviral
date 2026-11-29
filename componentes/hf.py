"""Gera a composição HyperFrames (index.html) de um corte: vídeo base, palco, gráficos, legenda karaokê e efeitos."""
import json, os, re, shutil, sys

SFX = r"C:\Cortes\_ferramentas\sfx-kit\sounds"
GSAP = r"C:\Cortes\_ferramentas\motion\node_modules\gsap\dist\gsap.min.js"
J = json.dumps

CSS = r"""
:root{--palco:#F4F4F6;--tinta:#111111;--azul:#2F5BFF;--laranja:#FFA51F;--vermelho:#E5322D;--verde:#16A34A;
--marca:#FFE14D;--cinza:#9CA3AF;--marinho-a:#06123A;--marinho-b:#0B2A8C}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#F4F4F6}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Inter",sans-serif;color:var(--tinta)}
.cheio{position:absolute;inset:0}
#plate{background:radial-gradient(520px 420px at 18% 12%,rgba(169,196,255,.75),transparent 70%),
 radial-gradient(560px 460px at 88% 30%,rgba(255,211,181,.8),transparent 70%),var(--palco)}
#navy{background:radial-gradient(700px 600px at 80% 10%,rgba(47,91,255,.45),transparent 70%),
 linear-gradient(160deg,var(--marinho-a),var(--marinho-b));opacity:0}
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;transform-origin:50% 0%;z-index:2}
#cam-shift{position:absolute;inset:0;transform-origin:50% 42%}
#base{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.camada{position:absolute;left:0;right:0;display:flex;justify-content:center;pointer-events:none}
.z5{z-index:5}.z6{z-index:6}.z7{z-index:7}.z8{z-index:8}.z9{z-index:9}
.pill{display:inline-flex;align-items:center;gap:18px;padding:22px 40px;border-radius:999px;font-weight:900;
 font-size:54px;letter-spacing:-.02em;white-space:nowrap;box-shadow:0 18px 40px rgba(6,18,58,.18)}
.pill.branca{background:rgba(255,255,255,.96);color:var(--tinta)}
.pill.azul{background:var(--azul);color:#fff}
.pill.laranja{background:var(--laranja);color:var(--tinta)}
.pill.navy{background:#06123A;color:#fff}
.pill .ponto{width:22px;height:22px;border-radius:50%;background:var(--azul);flex:none}
.pill.azul .ponto{background:#fff}
.pill b{color:var(--azul)} .pill.azul b,.pill.navy b{color:var(--laranja)} .pill.laranja b{color:#fff}
.rotulo{font-size:30px;font-weight:800;letter-spacing:.16em;text-transform:uppercase}
.card{background:rgba(255,255,255,.97);border-radius:40px;box-shadow:0 24px 60px rgba(6,18,58,.22);padding:40px 46px}
.titulo{font-weight:900;font-size:62px;line-height:1.08;letter-spacing:-.03em;text-align:center}
.mk{position:relative;display:inline-block;z-index:0}
.mk i{position:absolute;left:-8px;right:-8px;top:52%;bottom:-2px;background:var(--marca);border-radius:10px;
 z-index:-1;transform-origin:0 50%}
.mk.laranja i{background:var(--laranja)}
.x-stamp{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none}
.x-stamp svg{width:62%;height:62%;filter:drop-shadow(0 8px 18px rgba(229,50,45,.35))}
.lista{width:930px}
.item{display:flex;align-items:center;gap:26px;font-weight:800;font-size:54px;padding:10px 0;letter-spacing:-.01em}
.item .box{width:70px;height:70px;border-radius:18px;background:#EEF0F4;display:flex;align-items:center;
 justify-content:center;flex:none}
.item .box svg{width:40px;height:40px}
.vs{display:flex;gap:28px}
.vs .lado{width:440px;text-align:center;position:relative}
.vs .lado .num{font-size:120px;font-weight:900;letter-spacing:-.05em;line-height:1}
.risca{position:relative;display:inline-block}
.risca .linha{position:absolute;left:-12px;right:-12px;top:50%;height:20px;margin-top:-10px;border-radius:10px;
 background:var(--vermelho);transform-origin:0 50%}
.vazia{font-weight:900;font-size:110px;letter-spacing:-.04em;line-height:1.02;text-align:center;color:var(--tinta)}
.cap-grupo{position:absolute;left:0;right:0;top:1372px;display:flex;justify-content:center;opacity:0;z-index:20}
.cap-pill{max-width:900px;padding:16px 34px 18px;border-radius:26px;background:rgba(255,255,255,.95);
 box-shadow:0 10px 30px rgba(6,18,58,.22);text-align:center;font-weight:900;font-size:64px;line-height:1.12;
 letter-spacing:-.02em}
.cap-w{display:inline-block;color:#A3A3A3;margin:0 7px}
#prog{position:absolute;left:0;top:0;height:10px;width:1080px;background:var(--azul);transform-origin:0 50%;z-index:30}
.clone{position:absolute;width:240px;height:300px;border-radius:28px;background:#fff;box-shadow:0 14px 30px rgba(6,18,58,.18);
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.clone .av{width:110px;height:110px;border-radius:50%;background:linear-gradient(135deg,#A9C4FF,#FFD3B5)}
.clone .bar{width:150px;height:18px;border-radius:9px;background:#E5E7EB}
.clone .bar.c{width:100px}
"""

ICONES = {
    "x": '<svg viewBox="0 0 100 100"><path d="M18 18 L82 82 M82 18 L18 82" stroke="#E5322D" stroke-width="16" stroke-linecap="round" fill="none"/></svg>',
    "check": '<svg viewBox="0 0 100 100"><path d="M18 54 L42 76 L84 26" stroke="#16A34A" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
    "aviao": '<svg viewBox="0 0 100 100"><path d="M8 56 L92 22 L70 86 L50 62 Z M50 62 L92 22" fill="#2F5BFF" stroke="#2F5BFF" stroke-width="4" stroke-linejoin="round"/></svg>',
    "youtube": '<svg viewBox="0 0 100 100"><rect x="6" y="20" width="88" height="60" rx="18" fill="#E5322D"/><path d="M42 36 L66 50 L42 64 Z" fill="#fff"/></svg>',
    "papel": '<svg viewBox="0 0 100 100"><path d="M22 8 H62 L80 26 V92 H22 Z" fill="#fff" stroke="#111" stroke-width="5" stroke-linejoin="round"/><path d="M62 8 V26 H80" fill="none" stroke="#111" stroke-width="5"/><path d="M32 44 H70 M32 58 H70 M32 72 H58" stroke="#9CA3AF" stroke-width="5" stroke-linecap="round"/></svg>',
    "caneta": '<svg viewBox="0 0 100 100"><path d="M70 10 L90 30 L38 82 L14 88 L20 64 Z" fill="#FFA51F" stroke="#111" stroke-width="5" stroke-linejoin="round"/><path d="M62 18 L82 38" stroke="#111" stroke-width="5"/></svg>',
    "celular": '<svg viewBox="0 0 100 100"><rect x="28" y="6" width="44" height="88" rx="10" fill="#111"/><rect x="33" y="16" width="34" height="64" rx="4" fill="#A9C4FF"/></svg>',
    "dolar": '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#16A34A"/><text x="50" y="68" font-size="54" font-weight="900" text-anchor="middle" fill="#fff" font-family="Inter">$</text></svg>',
    "real": '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#FFA51F"/><text x="50" y="66" font-size="40" font-weight="900" text-anchor="middle" fill="#111" font-family="Inter">R$</text></svg>',
    "coracao": '<svg viewBox="0 0 100 100"><path d="M50 86 C10 58 6 30 26 18 C38 11 48 18 50 28 C52 18 62 11 74 18 C94 30 90 58 50 86 Z" fill="#E5322D"/></svg>',
    "seta": '<svg viewBox="0 0 100 100"><path d="M10 50 H80 M58 26 L84 50 L58 74" stroke="#111" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
    "alvo": '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#2F5BFF"/><circle cx="50" cy="50" r="28" fill="#fff"/><circle cx="50" cy="50" r="14" fill="#FFA51F"/></svg>',
}


class Comp:
    def __init__(self, dur):
        self.dur = dur; self.h = []; self.js = []; self.aud = []; self.n = 0; self.sfx_usados = set(); self.log = []; self.sons = []

    def id(self, p):
        self.n += 1; return f"{p}{self.n}"

    def clip(self, inner, t0, t1, top, z=6, extra_style="", cls="camada"):
        cid = self.id("c")
        t1 = min(t1, self.dur)
        self.log.append((t0, t1, sys._getframe(1).f_code.co_name, re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner)).strip()[:90]))
        self.h.append(f'<div id="{cid}" class="clip {cls} z{z}" data-start="{t0:.3f}" data-duration="{max(0.05, t1 - t0):.3f}" '
                      f'data-track-index="2" style="top:{top}px;{extra_style}">{inner}</div>')
        return cid

    def t(self, s):
        self.js.append(s)

    def sfx(self, nome, t, vol=0.5):
        if t < 0 or t >= self.dur - 0.05:
            return
        sid = self.id("s"); self.sfx_usados.add(nome); self.sons.append((t, nome))
        self.aud.append(f'<audio id="{sid}" class="clip" src="assets/sfx/{nome}.wav" data-start="{t:.3f}" '
                        f'data-volume="{vol}" data-track-index="9"></audio>')

    # ---------- entradas e saídas padrão ----------
    def entra(self, sel, t, y=30, esc=0.92, d=0.3):
        if t <= 0.001:
            self.t(f'tl.set({J(sel)},{{opacity:1,y:0,scale:1}},0);'); return
        self.t(f'tl.fromTo({J(sel)},{{opacity:0,y:{y},scale:{esc}}},{{opacity:1,y:0,scale:1,duration:{d},ease:"back.out(1.7)"}},{t:.3f});')

    def sai(self, sel, t, d=0.25):
        self.t(f'tl.fromTo({J(sel)},{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(12px)",duration:{d},ease:"power2.in",immediateRender:false}},{t:.3f});')

    # ---------- componentes ----------
    def credito(self, t0, t1, nome="Gabriel Breier"):
        i = self.id("cr")
        self.clip(f'<div id="{i}" class="pill branca" style="font-size:36px;padding:16px 30px"><span class="ponto"></span>{nome}'
                  f'<span style="color:#9CA3AF;font-weight:700"> · corte</span></div>', t0, t1, 176, z=8,
                  extra_style="justify-content:flex-start;padding-left:56px")
        self.entra(f"#{i}", t0, y=-20); self.sai(f"#{i}", t1 - 0.3)

    def pilula(self, html, t0, t1, top, estilo="branca", som="pop-small-in", fonte=None, icone=None):
        i = self.id("p")
        ic = f'<span style="width:64px;height:64px;display:inline-flex">{ICONES[icone]}</span>' if icone else ""
        fs = f"font-size:{fonte}px;" if fonte else ""
        self.clip(f'<div id="{i}" class="pill {estilo}" style="{fs}">{ic}{html}</div>', t0, t1, top)
        self.entra(f"#{i}", t0); self.sai(f"#{i}", t1 - 0.28)
        if som: self.sfx(som, t0, 0.45)
        return i

    def titulo_topo(self, html, t0, t1, top=250, fonte=58, marca_em=None, som="whoosh-fast-soft"):
        """Lacuna aberta: fica no topo até t1. marca_em = tempo em que o marca-texto do <span class=mk> cresce."""
        i = self.id("tt")
        self.clip(f'<div id="{i}" class="card titulo" style="font-size:{fonte}px;padding:30px 44px;max-width:980px">{html}</div>',
                  t0, t1, top, z=7)
        if t0 > 0.001:
            self.t(f'tl.fromTo("#{i}",{{opacity:0,y:-40,scale:.94}},{{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(1.6)"}},{t0:.3f});')
        self.t(f'tl.fromTo("#{i} .mk i",{{scaleX:0}},{{scaleX:1,duration:.28,ease:"power2.out"}},{(marca_em or t0 + 0.3):.3f});')
        self.sai(f"#{i}", t1 - 0.28)
        if som: self.sfx(som, t0, 0.35)
        if marca_em: self.sfx("writing-highlighter", marca_em, 0.35)
        return i

    def marca_texto(self, html, t0, t1, top, marcas, fonte=64, estilo_card=True):
        """html contém <span class="mk" data-k="0"><i></i>palavra</span>...; marcas = lista de tempos (um por data-k)."""
        i = self.id("mt")
        cls = "card titulo" if estilo_card else "titulo"
        self.clip(f'<div id="{i}" class="{cls}" style="font-size:{fonte}px;max-width:980px">{html}</div>', t0, t1, top)
        self.entra(f"#{i}", t0); self.sai(f"#{i}", t1 - 0.28)
        for k, tm in enumerate(marcas):
            self.t(f'tl.fromTo("#{i} .mk[data-k=\'{k}\'] i",{{scaleX:0}},{{scaleX:1,duration:.26,ease:"power2.out"}},{tm:.3f});')
            self.sfx("writing-highlighter", tm, 0.3)
        self.sfx("pop-small-in", t0, 0.35)
        return i

    def contador(self, t0, t1, top, de, ate, prefixo="", sufixo="", rotulo="", conta_em=None, dur=0.8, cor="var(--azul)", dec=0):
        i = self.id("ct")
        self.clip(f'<div id="{i}" class="card" style="text-align:center;padding:30px 60px">'
                  f'<div id="{i}n" style="font-size:150px;font-weight:900;letter-spacing:-.05em;line-height:1;color:{cor}">{prefixo}{de}{sufixo}</div>'
                  f'<div class="rotulo" style="color:#6B7280;margin-top:10px">{rotulo}</div></div>', t0, t1, top)
        self.entra(f"#{i}", t0)
        c0 = conta_em or t0 + 0.15
        self.t(f'(function(){{var o={{v:{de}}};tl.fromTo(o,{{v:{de}}},{{v:{ate},duration:{dur},ease:"power3.out",onUpdate:function(){{'
               f'document.getElementById("{i}n").textContent={J(prefixo)}+o.v.toLocaleString("pt-BR",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+{J(sufixo)};}}}},{c0:.3f});}})();')
        self.t(f'tl.fromTo("#{i}n",{{scale:1}},{{scale:1.08,duration:.12,yoyo:true,repeat:1,ease:"power2.out"}},{c0 + dur:.3f});')
        self.sai(f"#{i}", t1 - 0.28)
        self.sfx("data-countup-medium", c0, 0.35); self.sfx("data-number-land", c0 + dur - 0.05, 0.45)
        return i

    def lista(self, titulo, itens, t0, t1, top, tipo="x", base_k=0, total=None):
        """itens = [(texto, t_entra, t_marca)], tipo x (vermelho) ou check (verde). Contador 'n de N' no título."""
        i = self.id("ls"); N = total or len(itens)
        linhas = "".join(f'<div class="item" id="{i}i{k}"><div class="box"><span id="{i}m{k}" style="display:flex">{ICONES[tipo]}</span></div>'
                         f'<span>{tx}</span></div>' for k, (tx, _, _) in enumerate(itens))
        self.clip(f'<div id="{i}" class="card lista"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">'
                  f'<div class="rotulo" style="color:#2F5BFF">{titulo}</div><div class="rotulo" id="{i}k" style="color:#6B7280">{base_k} de {N}</div></div>'
                  f'{linhas}</div>', t0, t1, top)
        self.entra(f"#{i}", t0)
        for k, (tx, te, tm) in enumerate(itens):
            self.t(f'tl.fromTo("#{i}i{k}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.22,ease:"power3.out"}},{te:.3f});')
            self.t(f'tl.fromTo("#{i}m{k}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.18,ease:"back.out(2.5)"}},{tm:.3f});')
            self.t(f'tl.set("#{i}k",{{textContent:"{base_k + k + 1} de {N}"}},{tm:.3f});')
            self.t(f'tl.fromTo("#{i}i{k} > span",{{color:"#111111"}},{{color:"{"#9CA3AF" if tipo == "x" else "#111111"}",duration:.2}},{tm + 0.1:.3f});')
            self.sfx(f"tone-step-{min(5, (base_k + k) % 5 + 1)}", te, 0.3)
            self.sfx("notification-failure-knock" if tipo == "x" else "writing-pen-tick", tm, 0.4)
        self.sai(f"#{i}", t1 - 0.28)
        return i

    def versus(self, esq, dir_, t0, t1, top, x_em=None, lado_x="esq", check_em=None):
        """esq/dir_ = (rotulo, numero_ou_texto, legenda). Carimbo X no lado_x em x_em."""
        i = self.id("vs")
        def lado(k, d):
            return (f'<div class="card lado" id="{i}{k}"><div class="rotulo" style="color:#2F5BFF">{d[0]}</div>'
                    f'<div class="num">{d[1]}</div><div style="font-size:38px;font-weight:800;color:#6B7280;margin-top:8px">{d[2]}</div>'
                    f'<div class="x-stamp" id="{i}{k}x" style="opacity:0">{ICONES["x"]}</div>'
                    f'<div class="x-stamp" id="{i}{k}c" style="opacity:0">{ICONES["check"]}</div></div>')
        self.clip(f'<div class="vs">{lado("e", esq)}{lado("d", dir_)}</div>', t0, t1, top)
        self.t(f'tl.fromTo("#{i}e",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.32,ease:"back.out(1.5)"}},{t0:.3f});')
        self.t(f'tl.fromTo("#{i}d",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.32,ease:"back.out(1.5)"}},{t0 + 0.22:.3f});')
        self.sfx("whoosh-fast-soft", t0, 0.35)
        if x_em:
            k = "e" if lado_x == "esq" else "d"
            self.t(f'tl.fromTo("#{i}{k}x",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.16,ease:"power3.out"}},{x_em:.3f});')
            self.t(f'tl.fromTo("#{i}{k}",{{x:0}},{{keyframes:{{x:[-10,10,-7,7,0]}},duration:.22}},{x_em + 0.12:.3f});')
            self.sfx("notification-failure-knock", x_em, 0.5)
        if check_em:
            k = "d" if lado_x == "esq" else "e"
            self.t(f'tl.fromTo("#{i}{k}c",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.16,ease:"power3.out"}},{check_em:.3f});')
            self.sfx("notification-success-soft", check_em, 0.4)
        self.t(f'tl.fromTo(["#{i}e","#{i}d"],{{filter:"blur(0px)"}},{{opacity:0,filter:"blur(12px)",duration:.25,ease:"power2.in",immediateRender:false}},{t1 - 0.28:.3f});')
        return i

    def risca_cai(self, html, t0, t_risca, t_cai, t1, top, fonte=96, cor_card=True, resto=None):
        """Palavra (ou pílula) riscada em vermelho que cai. resto = html que fica no lugar depois (opcional)."""
        i = self.id("rc")
        rest = f'<div id="{i}r" style="position:absolute;left:0;right:0;top:0;display:flex;justify-content:center;opacity:0">{resto}</div>' if resto else ""
        bg = "background:rgba(255,255,255,.97);border-radius:30px;padding:14px 40px;box-shadow:0 18px 40px rgba(6,18,58,.18);" if cor_card else ""
        self.clip(f'<div style="position:relative"><div id="{i}" class="risca" data-layout-allow-occlusion data-layout-allow-overlap style="font-size:{fonte}px;font-weight:900;letter-spacing:-.03em;{bg}">'
                  f'{html}<span class="linha" id="{i}l"></span></div>{rest}</div>', t0, t1, top, extra_style="")
        self.entra(f"#{i}", t0)
        self.t(f'tl.fromTo("#{i}l",{{scaleX:0}},{{scaleX:1,duration:.16,ease:"power2.out"}},{t_risca:.3f});')
        self.t(f'tl.fromTo("#{i}",{{y:0,rotation:0,opacity:1}},{{y:520,x:160,rotation:28,opacity:0,duration:.55,ease:"power2.in"}},{t_cai:.3f});')
        self.sfx("swish-medium", t_risca, 0.4); self.sfx("reverse-whoosh-short-soft", t_cai, 0.35)
        if resto:
            self.t(f'tl.fromTo("#{i}r",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{t_cai + 0.2:.3f});')
            self.sai(f"#{i}r", t1 - 0.28)
        return i

    def chips(self, itens, t0, t1, top, estilo="branca", fonte=46):
        """Pílulas pequenas que aparecem uma a uma, na palavra falada. itens = [(html, t)]."""
        i = self.id("ch")
        ps = "".join(f'<div id="{i}k{k}" class="pill {estilo}" style="font-size:{fonte}px;padding:16px 30px">{h}</div>'
                     for k, (h, _) in enumerate(itens))
        self.clip(f'<div id="{i}" style="display:flex;flex-wrap:wrap;gap:16px;justify-content:center;max-width:980px">{ps}</div>',
                  t0, t1, top)
        for k, (_, t) in enumerate(itens):
            self.t(f'tl.fromTo("#{i}k{k}",{{opacity:0,y:24,scale:.85}},{{opacity:1,y:0,scale:1,duration:.22,ease:"back.out(2)"}},{t:.3f});')
            self.sfx(f"tone-step-{k % 5 + 1}", t, 0.3)
        self.sai(f"#{i}", t1 - 0.28)
        return i

    def icone(self, nome, t0, t1, top, tam=150, x=0, som="pop-medium-in"):
        i = self.id("ic")
        self.clip(f'<div id="{i}" style="width:{tam}px;height:{tam}px;margin-left:{x}px">{ICONES[nome]}</div>', t0, t1, top)
        self.t(f'tl.fromTo("#{i}",{{opacity:0,scale:.4,rotation:-12}},{{opacity:1,scale:1,rotation:0,duration:.4,ease:"elastic.out(1,.6)"}},{t0:.3f});')
        self.sai(f"#{i}", t1 - 0.25)
        if som: self.sfx(som, t0, 0.35)
        return i

    def clones(self, t0, t1, top, n=9, rotulo=None):
        """Cartão 'influenciador genérico' que se multiplica em grade 3x3 e desbota."""
        i = self.id("cl"); cards = []
        for k in range(n):
            r, c = divmod(k, 3)
            cards.append(f'<div class="clone" id="{i}k{k}" style="left:{c * 270}px;top:{r * 220}px;transform-origin:50% 50%">'
                         f'<div class="av"></div><div class="bar"></div><div class="bar c"></div></div>')
        lab = f'<div id="{i}t" class="pill azul" style="position:absolute;left:50%;top:{220 + 130}px;font-size:58px;margin-left:-260px;width:520px;justify-content:center">{rotulo}</div>' if rotulo else ""
        self.clip(f'<div id="{i}" style="position:relative;width:780px;height:{2 * 220 + 300}px">{"".join(cards)}{lab}</div>', t0, t1, top)
        for k in range(n):
            self.t(f'tl.fromTo("#{i}k{k}",{{opacity:0,scale:.6}},{{opacity:1,scale:.82,duration:.22,ease:"back.out(2)"}},{t0 + 0.04 * k:.3f});')
        self.t(f'tl.fromTo("#{i} .clone",{{opacity:1}},{{opacity:.35,duration:.4}},{t0 + 0.7:.3f});')
        if rotulo:
            self.t(f'tl.fromTo("#{i}t",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{t0 + 0.75:.3f});')
        self.sai(f"#{i}", t1 - 0.28)
        self.sfx("pop-small-in", t0, 0.3); self.sfx("transform-grow", t0 + 0.05, 0.3)
        return i

    def palco(self, t_in, t_out, cor="claro", y_cartao=660, escala=0.86, shift=-300):
        """Rosto vira cartão na parte de baixo; fundo claro (ou marinho) aparece em cima para os gráficos."""
        self.log.append((t_in, t_out, "palco", f"rosto vira cartão, fundo {cor}"))
        self.t(f'tl.fromTo("#cam",{{y:0,scale:1,borderRadius:0}},{{y:{y_cartao},scale:{escala},borderRadius:56,duration:.42,ease:"power3.inOut"}},{t_in:.3f});')
        self.t(f'tl.fromTo("#cam-shift",{{y:0}},{{y:{shift},duration:.42,ease:"power3.inOut"}},{t_in:.3f});')
        self.t(f'tl.fromTo("#cam",{{y:{y_cartao},scale:{escala},borderRadius:56}},{{y:0,scale:1,borderRadius:0,duration:.4,ease:"power3.inOut",immediateRender:false}},{t_out:.3f});')
        self.t(f'tl.fromTo("#cam-shift",{{y:{shift}}},{{y:0,duration:.4,ease:"power3.inOut",immediateRender:false}},{t_out:.3f});')
        if cor == "marinho":
            self.fundo_marinho(t_in, t_out)
        self.sfx("whoosh-medium-soft", t_in - 0.05, 0.4); self.sfx("whoosh-fast-soft", t_out - 0.05, 0.3)

    def fundo_marinho(self, t_in, t_out):
        self.t(f'tl.fromTo("#navy",{{opacity:0}},{{opacity:1,duration:.3}},{t_in:.3f});')
        self.t(f'tl.fromTo("#navy",{{opacity:1}},{{opacity:0,duration:.3,immediateRender:false}},{t_out:.3f});')

    def tela_vazia(self, palavras, t1, top=640, fonte=110, cor="var(--tinta)"):
        """Virada: a câmera some, tela limpa só com o texto entrando palavra por palavra. palavras=[(html,t)]."""
        t0 = palavras[0][1]
        self.log.append((t0, t1, "tela_vazia", "tela limpa: " + re.sub(r"<[^>]+>", "", " ".join(h for h, _ in palavras))))
        self.t(f'tl.fromTo("#cam",{{opacity:1}},{{opacity:0,duration:.18}},{t0 - 0.12:.3f});')
        self.t(f'tl.fromTo("#cam",{{opacity:0}},{{opacity:1,duration:.22,immediateRender:false}},{t1 - 0.2:.3f});')
        i = self.id("tv")
        spans = "".join(f'<span id="{i}w{k}" style="display:inline-block;margin:0 14px">{h}</span>' for k, (h, _) in enumerate(palavras))
        self.clip(f'<div id="{i}" class="vazia" style="font-size:{fonte}px;max-width:960px;color:{cor}">{spans}</div>', t0 - 0.1, t1, top, z=9)
        for k, (_, t) in enumerate(palavras):
            self.t(f'tl.fromTo("#{i}w{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.16,ease:"power3.out"}},{t:.3f});')
        self.sai(f"#{i}", t1 - 0.22, 0.2)
        self.sfx("reverse-whoosh-short-soft", t0 - 0.25, 0.4)

    def zoom_cam(self, t, esc=1.08, d=2.0):
        """Empurrão lento de câmera (respiro de estímulo sem corte)."""
        self.t(f'tl.fromTo("#cam-shift",{{scale:1}},{{scale:{esc},duration:{d},ease:"sine.inOut",transformOrigin:"50% 40%"}},{t:.3f});')
        self.t(f'tl.fromTo("#cam-shift",{{scale:{esc}}},{{scale:1,duration:.01,immediateRender:false}},{t + d + 0.01:.3f});')

    # ---------- legenda karaokê ----------
    def legenda(self, palavras, chaves=(), max_pal=4, max_dur=1.7, ocultar=(), fim_fala=None):
        """palavras = [{'w','a','b'}] em tempo editado. chaves = radicais destacados em azul/laranja."""
        grupos, cur = [], []
        for k, p in enumerate(palavras):
            cur.append(p)
            prox = palavras[k + 1] if k + 1 < len(palavras) else None
            fim_frase = re.search(r"[.!?]$", p["w"]) is not None
            pausa = prox is not None and prox["a"] - p["b"] > 0.22
            longo = cur[-1]["b"] - cur[0]["a"] > max_dur
            if len(cur) >= max_pal or prox is None or fim_frase or pausa or longo or (re.search(r",$", p["w"]) and len(cur) >= 2):
                grupos.append(cur); cur = []
        for g, grupo in enumerate(grupos):
            a = grupo[0]["a"] - 0.04
            prox_a = grupos[g + 1][0]["a"] - 0.04 if g + 1 < len(grupos) else self.dur
            b = min(prox_a, grupo[-1]["b"] + 0.35)
            ultimo = g == len(grupos) - 1
            if ultimo and fim_fala:
                b = min(self.dur, fim_fala + 0.45)
            if any(o0 <= a < o1 for o0, o1 in ocultar):
                continue
            gid = f"cg{g}"
            spans = []
            for k, p in enumerate(grupo):
                txt = re.sub(r"[.,;:]+$", "", p["w"])
                spans.append(f'<span class="cap-w" id="{gid}w{k}">{txt}</span>')
            self.h.append(f'<div id="{gid}" class="clip cap-grupo" data-start="{a:.3f}" data-duration="{max(0.08, b - a):.3f}" '
                          f'data-track-index="3"><div class="cap-pill" id="{gid}p">{"".join(spans)}</div></div>')
            self.t(f'tl.fromTo("#{gid}",{{opacity:0}},{{opacity:1,duration:.06}},{a:.3f});')
            self.t(f'tl.fromTo("#{gid}p",{{scale:.94}},{{scale:1,duration:.16,ease:"back.out(2)"}},{a:.3f});')
            if ultimo and fim_fala:
                self.t(f'tl.fromTo("#{gid}p",{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(12px)",duration:.3,ease:"power2.in",immediateRender:false}},{fim_fala + 0.1:.3f});')
            for k, p in enumerate(grupo):
                limpa = re.sub(r"[^\wà-úÀ-Ú-]", "", p["w"].lower())
                chave = any(limpa.startswith(c) for c in chaves)
                cor = "#2F5BFF" if chave else "#111111"
                self.t(f'tl.fromTo("#{gid}w{k}",{{color:"#A3A3A3"}},{{color:"{cor}",duration:.08,ease:"none"}},{max(a, p["a"] - 0.03):.3f});')
                if chave:
                    self.t(f'tl.fromTo("#{gid}w{k}",{{scale:1}},{{scale:1.08,duration:.12,yoyo:true,repeat:1}},{p["a"]:.3f});')

    # ---------- abertura e fechamento ----------
    def gancho(self, html, sai_em=1.9, top=270, fonte=78, marca_em=0.45):
        """Quadro 0 com impacto: punch-in 1,15 -> 1,0 em 300 ms + texto-gancho entrando com escala + hit de entrada."""
        self.t('tl.fromTo("#cam-shift",{scale:1.15},{scale:1,duration:.32,ease:"expo.out"},0);')
        i = self.id("gk")
        self.clip(f'<div id="{i}" class="card titulo" style="font-size:{fonte}px;padding:30px 48px;max-width:1000px;line-height:1.04">{html}</div>',
                  0.0, sai_em + 0.3, top, z=8)
        self.t(f'tl.fromTo("#{i}",{{opacity:.35,scale:1.28,y:-10}},{{opacity:1,scale:1,y:0,duration:.26,ease:"back.out(1.8)"}},0);')
        self.t(f'tl.fromTo("#{i} .mk i",{{scaleX:0}},{{scaleX:1,duration:.26,ease:"power2.out"}},{marca_em:.3f});')
        self.sai(f"#{i}", sai_em, 0.28)
        self.sfx("boom-hit-medium", 0.0, 0.5); self.sfx("whoosh-fast-soft", 0.0, 0.3)
        self.sfx("writing-highlighter", marca_em, 0.3)
        return i

    def fechamento(self, t_fala, loop=False):
        """Respiro depois da última palavra: push-in lento, crédito e (versão final) fade para o marinho."""
        d = self.dur - t_fala
        alvo = 1.15 if loop else 1.05   # no loop termina no mesmo enquadramento do quadro 0 (1,15)
        self.t(f'tl.fromTo("#cam-shift",{{scale:1}},{{scale:{alvo},duration:{d:.3f},ease:"{"power1.in" if loop else "sine.out"}",immediateRender:false}},{t_fala:.3f});')
        i = self.id("fc")
        if loop:   # mesmo selo do quadro 0, no mesmo lugar
            self.clip(f'<div id="{i}" class="pill branca" style="font-size:36px;padding:16px 30px"><span class="ponto"></span>Gabriel Breier'
                      f'<span style="color:#9CA3AF;font-weight:700"> · corte</span></div>', t_fala + 0.02, self.dur, 176, z=8,
                      extra_style="justify-content:flex-start;padding-left:56px")
            self.t(f'tl.fromTo("#{i}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.22,ease:"power3.out"}},{t_fala + 0.02:.3f});')
        else:
            self.clip(f'<div id="{i}" class="pill branca" style="font-size:46px;padding:20px 40px"><span class="ponto"></span>Gabriel Breier'
                      f'<span style="color:#2F5BFF"> · segue pra mais</span></div>', t_fala + 0.05, self.dur, 300, z=8)
            self.entra(f"#{i}", t_fala + 0.05)
            self.sfx("pop-small-in", t_fala + 0.05, 0.3)
            self.h.append(f'<div id="fade-c" class="clip" data-start="{self.dur - 0.45:.3f}" data-duration="0.45" data-track-index="5" '
                          f'style="position:absolute;inset:0;z-index:50"><div id="fade" style="position:absolute;inset:0;background:#06123A;opacity:0"></div></div>')
            self.t(f'tl.fromTo("#fade",{{opacity:0}},{{opacity:1,duration:.42,ease:"power1.in"}},{self.dur - 0.45:.3f});')

    def progresso(self):
        self.h.append(f'<div id="prog-c" class="clip" data-start="0" data-duration="{self.dur:.3f}" data-track-index="4" '
                      f'style="position:absolute;left:0;top:0;width:1080px;height:10px;z-index:30"><div id="prog"></div></div>')
        self.t(f'tl.fromTo("#prog",{{scaleX:0}},{{scaleX:1,duration:{self.dur:.3f},ease:"none"}},0);')

    # ---------- montagem ----------
    def escrever(self, pasta, base_mp4):
        os.makedirs(os.path.join(pasta, "assets", "sfx"), exist_ok=True)
        shutil.copy(base_mp4, os.path.join(pasta, "assets", "base.mp4"))
        shutil.copy(GSAP, os.path.join(pasta, "assets", "gsap.min.js"))
        for nome in self.sfx_usados:
            for raiz, _, arqs in os.walk(SFX):
                if nome + ".wav" in arqs:
                    shutil.copy(os.path.join(raiz, nome + ".wav"), os.path.join(pasta, "assets", "sfx", nome + ".wav"))
                    break
        html = f"""<!doctype html>
<html lang="pt-BR">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.dur:.3f}" data-width="1080" data-height="1920" data-fps="30">
<div id="plate" class="cheio"></div>
<div id="navy" class="cheio"></div>
<div id="cam"><div id="cam-shift">
<video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{self.dur:.3f}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
</div></div>
{chr(10).join(self.h)}
{chr(10).join(self.aud)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(self.js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>"""
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(html)


def tabela(c, palavras, extra, arquivo, titulo):
    """Tabela de batidas: tempo | fala | o que aparece | componente | som."""
    linhas = [f"# {titulo}", "", f"Duração: {c.dur:.1f} s · tempos no vídeo editado", "",
              "| tempo | fala | o que aparece | componente | som |", "|---|---|---|---|---|"]
    itens = sorted(c.log + extra, key=lambda x: x[0])
    for t0, t1, tipo, txt in itens:
        fala = " ".join(p["w"] for p in palavras if t0 - 0.15 <= p["a"] < max(t0 + 1.6, min(t1, t0 + 3)))
        sons = ", ".join(sorted({n for t, n in c.sons if t0 - 0.3 <= t <= t0 + 0.5})) or "—"
        linhas.append(f"| {t0:5.1f}–{t1:5.1f} s | {fala[:110]} | {txt.replace('|', '/')} | {tipo} | {sons} |")
    open(arquivo, "w", encoding="utf-8").write("\n".join(linhas) + "\n")