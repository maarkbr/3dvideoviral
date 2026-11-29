# REF-005 — Técnicas reproduzíveis

Ambiente: HyperFrames (HTML + GSAP) já instalado; componentes v3 em `C:\Cortes\projetos\gabriel-breier_conselho-jovem\scripts\hf3.py`.

| # | Técnica | Ferramenta | Dificuldade | Limitações |
|---|---|---|---|---|
| 1 | Tela/cartão inclinado em 3D que "respira" (câmera na mão) | CSS `perspective` + GSAP `rotationY/X` em loop senoidal | Baixa | O texto em perspectiva perde legibilidade se passar de ~12° |
| 2 | Palavra-chave que entra com rastro/desfoque | GSAP: `x`, `filter:blur`, `opacity`, `expo.out` | Baixa | Desfoque pesa no render 4K (usar ≤ 16 px) |
| 3 | Linha de gráfico que cresce com marcadores | SVG `path` + `stroke-dashoffset`; marcadores nos pontos do path (`getPointAtLength`) | Média | Os pontos precisam ser calculados antes (em Python), porque o render faz seek quadro a quadro |
| 4 | Vazamento de luz na virada | `div` com gradiente radial animando `x` e `opacity`, `mix-blend-mode:screen` | Baixa | Cuidado para não estourar o rosto |
| 5 | Tarjas empilhando (lista falada) | Pílulas com `rotation` pequena e stagger | Baixa | Máximo 3–4 tarjas |
| 6 | Chicote de saída | GSAP `x:-1200` em 2–3 quadros + `blur` horizontal (SVG `feGaussianBlur stdDeviation="20 0"`) | Média | O blur horizontal só existe via filtro SVG |
| 7 | Rolo de números (odômetro) | Coluna de números com `y` animado e `overflow:hidden`; desfoque vertical durante a velocidade | Média | Números precisam estar todos no DOM |
| 8 | Grade/bento que nasce de pontos | Cartões com `scale` 0 → 1 a partir de pontos, `cubic-bezier(0.45,0,0.2,1)`, stagger de 2 quadros | Média | Layout da grade feito à mão |
| 9 | Câmera viajando sobre plano 3D | Container 3D (`rotateX/Y`) + GSAP `x/y/scale` com `cubic-bezier(0.55,0,0.25,1)`, 1,2–1,4 s por viagem | Média | Precisa de conteúdo em todo o plano |
| 10 | Órbita em parallax | Ícones posicionados por ângulo (`cos/sin`), escala e blur pela profundidade (`sin`), `rotationX` no container | Alta | Muitos elementos com blur = render lento |
| 11 | Toque de interface por item | Som curto (`writing-pen-tick`, `click-button-soft` do sfx-kit) por item, a cada ~160 ms | Baixa | — |

## Código-base 1 — palavra-chave com rastro (técnica 2)
```js
// entra 3 quadros antes da fala (t = palavra.a - 0.10)
tl.fromTo("#chave", {opacity:0, x:-60, scale:1.08, filter:"blur(14px)"},
  {opacity:1, x:0, scale:1, filter:"blur(0px)", duration:.28, ease:"expo.out"}, t);
```

## Código-base 2 — linha de crescimento dourada com marcadores (técnica 3)
```html
<svg id="graf" viewBox="0 0 1000 500" style="width:900px;overflow:visible">
  <path id="curva" d="M40 460 C 220 440, 300 330, 420 320 S 640 180, 760 160 S 900 60, 960 40"
        fill="none" stroke="#E8CF8F" stroke-width="5" stroke-linecap="round"
        style="filter:drop-shadow(0 0 10px rgba(232,207,143,.7))" pathLength="1"
        stroke-dasharray="1" stroke-dashoffset="1"/>
</svg>
<div class="pill" id="m1" style="position:absolute">R$ 10 mi</div>
```
```js
tl.to("#curva", {strokeDashoffset:0, duration:.9, ease:"power2.inOut"}, t0);
// marcadores: posições calculadas no gerador (Python) e escritas no HTML
[["#m1", .35], ["#m2", .62], ["#m3", .9]].forEach(([id, f]) =>
  tl.fromTo(id, {opacity:0, scale:.6, y:10}, {opacity:1, scale:1, y:0, duration:.3, ease:"back.out(2)"}, t0 + .9*f));
```

## Código-base 3 — rolo de números/odômetro (técnica 7)
```html
<div style="height:180px;overflow:hidden;font:900 160px Inter;color:#F2F0EA">
  <div id="rolo">2015<br>2016<br>…<br>2026</div>
</div>
```
```js
const n = 11, h = 180;   // 11 passos, altura da linha
tl.fromTo("#rolo", {y:0, filter:"blur(0px)"}, {y:-n*h, duration:1.1, ease:"power3.inOut"}, t);
tl.to("#rolo", {filter:"blur(6px)", duration:.3, yoyo:true, repeat:1, ease:"sine.inOut"}, t + .25);
tl.to("#rolo", {color:"#E8CF8F", textShadow:"0 0 24px rgba(201,164,92,.6)", duration:.25}, t + 1.1);
```

## Código-base 4 — tela que respira (técnica 1)
```js
tl.fromTo("#tela", {rotationY:-9, rotationX:4},
  {rotationY:-7, rotationX:5, duration:DUR, ease:"sine.inOut"}, 0);   // container com perspective:1400px
```

## Receita — grade que nasce de pontos (técnica 8)
Cartões com posição final fixa; cada um começa com `scale:0.05` no seu centro e cresce para 1 em 330 ms com `cubic-bezier(0.45,0,0.2,1)` (curva medida no B), em stagger de 2 quadros a partir do cartão principal. Depois, a câmera (container) faz push-in de 1,0 para 1,6 em 1,2 s, com a mesma curva.
