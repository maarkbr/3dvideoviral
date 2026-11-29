"""Componentes v3 (PADRAO-REF-003 + identidade DARK RICO da §5A do manual): gancho datilografado, palavra-tela, empilhamento, placar de X, checks,
legenda estilo B (Editorial) e fontes Inter embutidas. Herda tudo do hf.Comp do v2."""
import os, re, shutil
from hf import Comp, ICONES, J

FONTES = r"C:\Cortes\_ferramentas\fontes\Inter-4.1\extras\otf"
ARQ_FONTES = {"Inter-Black.otf": (900, "normal"), "Inter-BlackItalic.otf": (900, "italic"),
              "Inter-ExtraBold.otf": (800, "normal"), "Inter-Bold.otf": (700, "normal")}

CSS3 = """
.dim{position:absolute;inset:0;background:radial-gradient(900px 1100px at 50% 45%,rgba(4,8,20,.42),rgba(4,8,20,.72));opacity:0}
.tela{font-weight:900;letter-spacing:-.035em;line-height:1.02;text-align:center;color:#fff;
 text-shadow:0 4px 4px rgba(0,0,0,.3),0 14px 40px rgba(0,0,0,.45);max-width:1000px}
.tela .w{display:inline-block;margin:0 .14em;opacity:0}
.tela .k,.cap-w.k{font-style:italic;color:#E8CF8F}
.tela .sub{display:block;font-size:.42em;letter-spacing:-.02em;margin-top:.15em}
.cap3{position:absolute;left:60px;right:60px;top:1318px;display:flex;flex-wrap:wrap;justify-content:center;align-items:baseline;opacity:0;z-index:20}
.cap-w{display:inline-block;margin:0 11px 4px;font-weight:900;font-size:74px;line-height:1.14;letter-spacing:-.03em;color:#fff;
 text-shadow:0 3px 3px rgba(0,0,0,.35),0 8px 26px rgba(0,0,0,.5)}
.cap-w.k{font-size:86px;letter-spacing:-.035em}
.qcard{background:rgba(255,255,255,.97);border-radius:36px;box-shadow:0 22px 54px rgba(6,18,58,.30);padding:26px 44px;
 display:flex;align-items:center;gap:26px;font-weight:900;font-size:64px;letter-spacing:-.03em;color:#111;position:relative}
.qcard .nt{font-size:58px;color:#E5322D;font-style:italic;white-space:nowrap}
.qcard .xb{width:84px;height:84px;flex:none}
.tally{display:flex;gap:14px;justify-content:center;margin-bottom:22px}
.tally i{width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.35);display:flex;align-items:center;justify-content:center;
 box-shadow:0 6px 14px rgba(0,0,0,.25)}
.tally i b{width:100%;height:100%;border-radius:50%;background:#E5322D;transform:scale(0);display:flex;align-items:center;justify-content:center;
 color:#fff;font-size:30px;font-style:normal;font-weight:900}
.ok{display:inline-flex;align-items:center;gap:16px;background:rgba(255,255,255,.97);border-radius:999px;padding:16px 34px 16px 18px;
 font-weight:900;font-size:58px;letter-spacing:-.03em;color:#111;box-shadow:0 16px 36px rgba(6,18,58,.28)}
.ok .v{width:62px;height:62px;border-radius:50%;background:#16A34A;display:flex;align-items:center;justify-content:center;flex:none}
.ok .v svg{width:40px;height:40px}
.pilha{display:flex;flex-direction:column;align-items:center;gap:0}
.pilha div{font-weight:900;letter-spacing:-.04em;line-height:1.0;color:#fff;opacity:0;text-shadow:0 8px 30px rgba(0,0,0,.45)}
"""
DARK = """
:root{--palco:#050505;--tinta:#F2F0EA;--azul:#C9A45C;--laranja:#C9A45C;--vermelho:#B3261E;--verde:#C9A45C;
--marca:#C9A45C;--cinza:#9A9AA0;--marinho-a:#050505;--marinho-b:#111214;--ouro:#C9A45C;--ouro-b:#E8CF8F}
html,body{background:#050505}
#plate{background:#050505}
#navy{background:linear-gradient(160deg,#050505,#111214)}
#base{filter:brightness(.84) contrast(1.14) saturate(.8)}
.vinheta{position:absolute;inset:0;pointer-events:none;
 background:radial-gradient(130% 95% at 50% 42%,rgba(5,5,5,0) 46%,rgba(5,5,5,.38) 72%,rgba(5,5,5,.78) 100%),
 linear-gradient(180deg,rgba(5,5,5,.45) 0%,rgba(5,5,5,0) 22%,rgba(5,5,5,0) 70%,rgba(5,5,5,.5) 100%)}
.grao{position:absolute;inset:0;pointer-events:none;opacity:.05;mix-blend-mode:overlay;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
.pill,.pill.branca,.pill.azul,.pill.laranja,.pill.navy,.card,.qcard,.ok{background:rgba(17,18,20,.78)!important;color:#F2F0EA!important;
 border:1px solid rgba(255,255,255,.10);box-shadow:0 18px 44px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.06)!important;
 -webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.pill b,.pill.azul b,.pill.navy b{color:#E8CF8F}
.pill .ponto{background:#C9A45C}
.tela{color:#F2F0EA}
.tela .k,.cap-w.k{color:#E8CF8F;text-shadow:0 0 22px rgba(201,164,92,.35),0 6px 22px rgba(0,0,0,.5)}
.cap-w{color:#F2F0EA}
.tally i{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.12)}
.tally i b{background:#F2F0EA;color:#050505}
.ok .v{background:transparent;border:3px solid #C9A45C}
.ok .v svg path{stroke:#E8CF8F}
.risca .linha{background:#B3261E;height:14px;margin-top:-7px}
#prog{background:#C9A45C;height:6px}
.pilha div{color:#F2F0EA}
"""
LINHA = 'fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
ICONES_DARK = {
    "real": f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" stroke="#C9A45C" {LINHA}/><text x="50" y="62" font-size="34" font-weight="800" text-anchor="middle" fill="#E8CF8F" font-family="Inter">R$</text></svg>',
    "dolar": f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" stroke="#F2F0EA" {LINHA}/><text x="50" y="66" font-size="46" font-weight="800" text-anchor="middle" fill="#F2F0EA" font-family="Inter">$</text></svg>',
    "seta": f'<svg viewBox="0 0 100 100"><path d="M12 50 H82 M60 28 L84 50 L60 72" stroke="#F2F0EA" {LINHA}/></svg>',
    "coracao": f'<svg viewBox="0 0 100 100"><path d="M50 84 C12 58 8 32 27 20 C39 13 48 20 50 30 C52 20 61 13 73 20 C92 32 88 58 50 84 Z" stroke="#F2F0EA" {LINHA}/></svg>',
    "alvo": f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" stroke="#F2F0EA" {LINHA}/><circle cx="50" cy="50" r="24" stroke="#F2F0EA" {LINHA}/><circle cx="50" cy="50" r="8" fill="#C9A45C"/></svg>',
    "celular": f'<svg viewBox="0 0 100 100"><rect x="28" y="6" width="44" height="88" rx="10" stroke="#F2F0EA" {LINHA}/><path d="M44 82 H56" stroke="#C9A45C" {LINHA}/></svg>',
    "x": f'<svg viewBox="0 0 100 100"><path d="M22 22 L78 78 M78 22 L22 78" stroke="#9A9AA0" {LINHA}/></svg>',
}
ICONES.update(ICONES_DARK)
# cores antigas escritas direto no HTML pelos componentes do v2 -> paleta dark (§5A)
TROCA_CORES = [("#06123A", "#050505"), ("#2F5BFF", "#C9A45C"), ("#FFA51F", "#C9A45C"), ("#FFE14D", "#C9A45C"),
               ("#E5322D", "#B3261E"), ("#16A34A", "#C9A45C"), ("rgba(255,255,255,.97)", "rgba(17,18,20,.78)"),
               ("rgba(255,255,255,.96)", "rgba(17,18,20,.78)"), ("rgba(6,18,58,.18)", "rgba(0,0,0,.5)")]

CHECK_SVG = '<svg viewBox="0 0 100 100"><path d="M20 54 L42 74 L82 28" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'


def _w(txt):
    return re.sub(r"[.,;:]+$", "", txt)


class Comp3(Comp):
    # ---------- fundo escurecido (o criador continua visível) ----------
    def dim(self, t0, t1, op=1.0, d_in=0.12, d_out=0.22):
        i = self.id("dm")
        self.h.append(f'<div id="{i}c" class="clip" data-start="{max(0, t0 - 0.01):.3f}" data-duration="{t1 - t0 + d_out + 0.02:.3f}" '
                      f'data-track-index="1" style="position:absolute;inset:0;z-index:4"><div id="{i}" class="dim"></div></div>')
        if t0 <= 0.001:
            self.t(f'tl.set("#{i}",{{opacity:{op}}},0);')
        else:
            self.t(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:{op},duration:{d_in}}},{t0:.3f});')
        self.t(f'tl.to("#{i}",{{opacity:0,duration:{d_out}}},{t1:.3f});')

    # ---------- gancho datilografado ----------
    def gancho3(self, palavras, fim, top=520, fonte=104, chaves=()):
        """palavras = [(texto, t)] em tempo editado; a frase se escreve no ritmo da voz, grande, sobre o criador escurecido."""
        self.t('tl.fromTo("#cam-shift",{scale:1.15},{scale:1,duration:.36,ease:"expo.out"},0);')
        self.dim(0.0, fim)
        i = self.id("gk")
        spans = []
        for k, (w, _) in enumerate(palavras):
            kk = " k" if any(_w(w).lower().startswith(c) for c in chaves) else ""
            txt = _w(w)
            if k == 0:
                txt = txt[:1].upper() + txt[1:]
            spans.append(f'<span class="w{kk}" id="{i}w{k}">{txt}</span>')
        self.clip(f'<div id="{i}" class="tela" style="font-size:{fonte}px">{"".join(spans)}</div>', 0.0, fim + 0.3, top, z=9)
        for k, (_, t) in enumerate(palavras):
            t = 0.0 if k == 0 else max(0.0, t - 0.03)
            if t <= 0.001:
                self.t(f'tl.set("#{i}w{k}",{{opacity:1}},0);')
            else:
                self.t(f'tl.fromTo("#{i}w{k}",{{opacity:0,y:18,scale:.92}},{{opacity:1,y:0,scale:1,duration:.15,ease:"back.out(2.2)"}},{t:.3f});')
        self.sai(f"#{i}", fim, 0.26)
        self.sfx("boom-hit-medium", 0.0, 0.5); self.sfx("whoosh-fast-soft", 0.0, 0.25)
        return i

    # ---------- palavra-tela ----------
    def palavra_tela(self, linhas, t0, t1, top=560, fonte=170, som="whoosh-fast-soft", impacto=False, escurece=True):
        """linhas = [(html, t)]: cada linha entra no seu tempo (escala 1,25 -> 1 em 220 ms). Fundo: criador escurecido."""
        if escurece:
            self.dim(t0 - 0.04, t1 - 0.1)
        i = self.id("pt")
        ls = "".join(f'<div id="{i}l{k}" style="opacity:0">{h}</div>' for k, (h, _) in enumerate(linhas))
        self.clip(f'<div id="{i}" class="tela" style="font-size:{fonte}px">{ls}</div>', t0 - 0.05, t1, top, z=9)
        for k, (_, t) in enumerate(linhas):
            self.t(f'tl.fromTo("#{i}l{k}",{{opacity:0,scale:1.25,y:10}},{{opacity:1,scale:1,y:0,duration:.22,ease:"back.out(2)"}},{t:.3f});')
        self.sai(f"#{i}", t1 - 0.24, 0.22)
        if som: self.sfx(som, t0 - 0.05, 0.35)
        if impacto: self.sfx("impact-medium-soft", t0, 0.45)
        return i

    # ---------- empilhamento (repetição vira imagem) ----------
    def empilha(self, itens, t1, top=430, fonte=128, cor_ult="#FFB23F", escurece=True):
        """itens = [(html, t)]: a cada repetição dita, uma linha nova empilha; a última em laranja."""
        t0 = itens[0][1]
        if escurece:
            self.dim(t0 - 0.04, t1 - 0.1)
        i = self.id("em")
        ls = "".join(f'<div id="{i}l{k}" style="font-size:{fonte}px;{"color:" + cor_ult + ";font-style:italic" if k == len(itens) - 1 else ""}">{h}</div>'
                     for k, (h, _) in enumerate(itens))
        self.clip(f'<div id="{i}" class="pilha">{ls}</div>', t0 - 0.05, t1, top, z=9)
        for k, (_, t) in enumerate(itens):
            self.t(f'tl.fromTo("#{i}l{k}",{{opacity:0,y:-30,scale:1.2}},{{opacity:1,y:0,scale:1,duration:.2,ease:"back.out(2.2)"}},{t:.3f});')
            self.sfx(f"tone-step-{k % 5 + 1}", t, 0.3)
        self.sai(f"#{i}", t1 - 0.24, 0.22)
        return i

    # ---------- placar de X (perguntas negadas) ----------
    def placar(self, perguntas, t_fim, top=1150, total=None, tally=True):
        """perguntas = [(html, t_entra, t_x)]: cartão grande no terço de baixo (o rosto fica livre); no 'não tem' entra o X
        e uma bolinha do placar acende. O cartão é a própria legenda."""
        n = total or len(perguntas)
        i = self.id("pl")
        bol = "".join(f'<i><b id="{i}b{k}">✕</b></i>' for k in range(n)) if tally else ""
        self.clip(f'<div id="{i}t" class="tally" style="opacity:0">{bol}</div>', perguntas[0][1] - 0.05, t_fim, top - 80, z=8)
        self.entra(f"#{i}t", perguntas[0][1], y=-10)
        self.sai(f"#{i}t", t_fim - 0.25)
        for k, (h, ta, tx) in enumerate(perguntas):
            fim = perguntas[k + 1][1] - 0.02 if k + 1 < len(perguntas) else t_fim
            c = f"{i}c{k}"
            self.clip(f'<div id="{c}" class="qcard"><span>{h}</span><span id="{c}x" class="xb">{ICONES["x"]}</span></div>', ta - 0.04, fim, top, z=8)
            self.t(f'tl.fromTo("#{c}",{{opacity:0,y:26,scale:.94}},{{opacity:1,y:0,scale:1,duration:.18,ease:"back.out(2)"}},{ta - 0.04:.3f});')
            self.t(f'tl.fromTo("#{c}x",{{opacity:0,scale:1.8,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:.2,ease:"back.out(2.5)"}},{tx:.3f});')
            self.t(f'tl.fromTo("#{c}",{{x:0}},{{x:8,duration:.04,yoyo:true,repeat:3}},{tx + 0.12:.3f});')
            if tally:
                self.t(f'tl.to("#{i}b{k}",{{scale:1,duration:.18,ease:"back.out(3)"}},{tx:.3f});')
            if k + 1 < len(perguntas):
                self.t(f'tl.to("#{c}",{{opacity:0,y:-18,duration:.12}},{fim - 0.1:.3f});')
            else:
                self.sai(f"#{c}", t_fim - 0.25)
            self.sfx("notification-failure-knock", tx, 0.35)
        return i

    # ---------- lista de checks (o que você controla) ----------
    def checks(self, itens, t1, top=1080):
        i = self.id("ck")
        ps = "".join(f'<div id="{i}k{k}" class="ok" style="opacity:0"><span class="v">{CHECK_SVG}</span>{h}</div>' for k, (h, _) in enumerate(itens))
        self.clip(f'<div id="{i}" style="display:flex;flex-wrap:wrap;gap:18px 18px;justify-content:center;max-width:1000px">{ps}</div>',
                  itens[0][1] - 0.05, t1, top, z=8)
        for k, (_, t) in enumerate(itens):
            self.t(f'tl.fromTo("#{i}k{k}",{{opacity:0,y:24,scale:.85}},{{opacity:1,y:0,scale:1,duration:.2,ease:"back.out(2.2)"}},{t:.3f});')
            self.sfx("writing-pen-tick", t, 0.35)
        self.sai(f"#{i}", t1 - 0.24, 0.22)
        return i

    # ---------- par de ícones (R$ -> $) ----------
    def conversao(self, t0, t_seta, t_dolar, t1, top=330, tam=190):
        i = self.id("cv")
        self.clip(f'<div id="{i}" style="display:flex;align-items:center;gap:30px">'
                  f'<div id="{i}a" style="width:{tam}px;height:{tam}px">{ICONES["real"]}</div>'
                  f'<div id="{i}s" style="width:{int(tam * .7)}px;height:{int(tam * .7)}px;filter:invert(1)">{ICONES["seta"]}</div>'
                  f'<div id="{i}b" style="width:{tam}px;height:{tam}px">{ICONES["dolar"]}</div></div>', t0 - 0.05, t1, top, z=8)
        self.t(f'tl.fromTo("#{i}a",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"elastic.out(1,.6)"}},{t0:.3f});')
        self.t(f'tl.fromTo("#{i}s",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.2,ease:"power3.out"}},{t_seta:.3f});')
        self.t(f'tl.fromTo("#{i}b",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"elastic.out(1,.6)"}},{t_dolar:.3f});')
        self.sai(f"#{i}", t1 - 0.25)
        self.sfx("pop-medium-in", t0, 0.35); self.sfx("whoosh-fast-soft", t_seta, 0.25); self.sfx("money-coin-drop", t_dolar, 0.35)
        return i

    # ---------- legenda: karaokê dark (manual §6) ----------
    def legenda(self, palavras, chaves=(), max_pal=4, max_dur=1.7, ocultar=(), fim_fala=None):
        """Grupo de 2–4 palavras entra junto (150 ms, mola) com as palavras ainda não faladas em branco a 55 %;
        a palavra falada acende a 100 % no seu tempo. No máximo 1 palavra-chave dourada por FRASE."""
        grupos, cur = [], []
        for k, p in enumerate(palavras):
            cur.append(p)
            prox = palavras[k + 1] if k + 1 < len(palavras) else None
            fim_frase = re.search(r"[.!?]$", p["w"]) is not None
            pausa = prox is not None and prox["a"] - p["b"] > 0.22
            longo = cur[-1]["b"] - cur[0]["a"] > max_dur
            if len(cur) >= max_pal or prox is None or fim_frase or pausa or longo or (re.search(r",$", p["w"]) and len(cur) >= 2):
                grupos.append(cur); cur = []
        chave_na_frase = False
        for g, grupo in enumerate(grupos):
            a = grupo[0]["a"] - 0.04
            prox_a = grupos[g + 1][0]["a"] - 0.04 if g + 1 < len(grupos) else self.dur
            b = min(prox_a, grupo[-1]["b"] + 0.35)
            ultimo = g == len(grupos) - 1
            if ultimo and fim_fala:
                b = min(self.dur, fim_fala + 0.45)
            for p in grupo:
                limpa = re.sub(r"[^\wà-úÀ-Ú-]", "", p["w"].lower())
                p["_k"] = (not chave_na_frase) and any(limpa.startswith(c) for c in chaves)
                chave_na_frase = chave_na_frase or p["_k"]
                if re.search(r"[.!?]$", p["w"]):
                    chave_na_frase = False
            if any(o0 - 0.02 <= a < o1 for o0, o1 in ocultar):
                continue
            corte = [o0 for o0, o1 in ocultar if a < o0 < b]
            if corte:
                b = min(corte) - 0.02
                if b - a < 0.2:
                    continue
            gid = f"cg{g}"
            spans = "".join(f'<span class="cap-w{" k" if p["_k"] else ""}" id="{gid}w{k}" style="opacity:.55">{_w(p["w"])}</span>'
                            for k, p in enumerate(grupo))
            self.h.append(f'<div id="{gid}" class="clip cap3" data-start="{a:.3f}" data-duration="{max(0.08, b - a):.3f}" '
                          f'data-track-index="3">{spans}</div>')
            self.t(f'tl.fromTo("#{gid}",{{opacity:0,y:14,scale:.96}},{{opacity:1,y:0,scale:1,duration:.15,ease:"back.out(2.2)"}},{a:.3f});')
            for k, p in enumerate(grupo):
                t = max(a + 0.02, p["a"] - 0.03)
                self.t(f'tl.to("#{gid}w{k}",{{opacity:1,duration:.07,ease:"none"}},{t:.3f});')
                if p["_k"]:
                    self.t(f'tl.fromTo("#{gid}w{k}",{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:"sine.out"}},{t:.3f});')
            if ultimo and fim_fala:
                self.t(f'tl.fromTo("#{gid}",{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(12px)",duration:.3,ease:"power2.in",immediateRender:false}},{fim_fala + 0.1:.3f});')

    # ---------- escrita com fontes embutidas ----------
    def escrever(self, pasta, base_mp4):
        super().escrever(pasta, base_mp4)
        for f in ARQ_FONTES:
            shutil.copy(os.path.join(FONTES, f), os.path.join(pasta, "assets", f))
        ff = "".join(f'@font-face{{font-family:"Inter";src:url(assets/{f});font-weight:{w};font-style:{s}}}'
                     for f, (w, s) in ARQ_FONTES.items())
        p = os.path.join(pasta, "index.html")
        html = open(p, encoding="utf-8").read().replace("<style>", "<style>" + ff + "\n", 1).replace("</style>", CSS3 + DARK + "</style>", 1)
        for a, b in TROCA_CORES:
            html = html.replace(a, b)
        html = html.replace('</div></div>\n', '</div></div>\n<div class="vinheta" style="z-index:3"></div><div class="grao" style="z-index:3"></div>\n', 1)
        open(p, "w", encoding="utf-8").write(html)
