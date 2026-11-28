# Identidade dos cortes: Gabriel Breier — DARK RICO

Desde 28/11/2026 o canal é **dark** (manual §5A, lição 8). A identidade clara da v1/v2 (palco branco, azul e laranja) está **aposentada**.

## Cores (§5A)
| Token | Valor | Uso |
|---|---|---|
| preto | #050505 | fundo, fade final |
| carvão | #111214 | cartões e pílulas (vidro escuro a 75–78% + blur 14 px + borda 1 px branca a 10%); texto atrás da pessoa |
| grafite | #2A2B2E | elementos secundários |
| branco quente | #F2F0EA | texto principal, legenda |
| cinza | #9A9AA0 | texto secundário, X de "não tem" |
| **dourado** | #C9A45C (brilho #E8CF8F) | **único acento**: 1 palavra por frase que carrega a ideia; barra de progresso; checks |
| vermelho escuro | #B3261E | só perda, risco ou erro de verdade (ex.: risco numa crença falsa) |

**Cor tem significado ou não existe** (lição 9). Na dúvida, branco.

## Tratamento de imagem
Vídeo com `brightness .84, contrast 1.14, saturate .80`, vinheta radial + gradiente escuro no topo e na base, grão fino (5% em overlay). A janela clara ao fundo fica cinza, o rosto continua natural.

## Tipografia
Inter Black (legenda, números, palavra-tela) e Inter Black Italic dourada (palavra-chave). Fontes embutidas de `_ferramentas\fontes\Inter-4.1\extras\otf`.

## Enquadramento (fonte 1920×1080 → 1080×1920)
- Aberto: recorte 540×960 (2,0×), olhos a ~40% da altura. Fechado (punch-in 1,18×) alternando a cada emenda.
- **Sem modo palco** na v3: o rosto fica em tela cheia; cartões no terço de baixo (y 1060–1300) ou no topo (y 170–330).

## Legenda — padrão: karaokê dark (derivado do estilo B do teste de 28/11/2026)

Teste de 5 s de 3 estilos sobre o corte02 (`projetos\gabriel-breier_conselho-jovem\teste-legendas\`, quadros lado a lado em `comparar_*.jpg` e `lado_a_lado.mp4`):

| Estilo | Legibilidade | Beleza/acabamento | Destaque | Ritmo | Nota | Problema visto |
|---|---|---|---|---|---|---|
| A · Marcador (marcador colorido atrás da palavra falada) | 8 | 6 | 8 | 7 | **7,0** | marcador encosta na palavra vizinha; contorno escuro suja o texto |
| **B · Editorial** (sem caixa, chave em itálico colorido) | 9 | 9 | 8,5 | 8,5 | **8,7** | precisa de sombra radial se o fundo ficar claro |
| C · Impacto (caixa alta, contorno preto, bloco amarelo) | 8 | 5 | 7 | 7 | **6,5** | cara de CapCut genérico; caixa alta lê devagar; til de "AÇÕES" cortado |

Melhor legenda das referências do TikTok: T01 = 7. Vencedor: **B**, depois adaptado ao manual novo (§6: karaokê com não faladas a 55%; §5A: dourado).

**Especificação (usar sempre):**
- Inter Black 74 px, branco quente #F2F0EA, **sem caixa**; sombra dupla `0 3px 3px rgba(0,0,0,.35), 0 8px 26px rgba(0,0,0,.5)`.
- 2 a 4 palavras por grupo. O grupo entra junto (opacidade 0→1, y 14→0, escala 0,96→1, 150 ms, `back.out(2.2)`) com as palavras **não faladas a 55%**; cada palavra **acende a 100%** 30 ms antes do som.
- **No máximo 1 palavra-chave por frase**, só se carregar a ideia: Inter Black Italic, #E8CF8F, 86 px, brilho dourado suave, pulo 1,0→1,06→1,0.
- Topo do bloco em y = 1318 (centro ≈ 1380), margens laterais de 60 px. Máximo 2 linhas.
- A legenda some quando há gancho datilografado, palavra-tela ou um cartão que já mostra a fala (placar, checks). Nunca sobrepor.
- Último grupo sai com blur (300 ms) 0,1 s depois da última palavra.
- Implementação: `projetos\gabriel-breier_conselho-jovem\scripts\hf3.py` (`Comp3.legenda`).

**Gancho e palavra-tela:** Inter Black 92–124 px (gancho, topo em y ≈ 290, fora dos olhos) e 112–170 px (palavra-tela), branco quente, chave dourada itálica, sobre o criador escurecido (gradiente radial rgba(4,8,20,.42→.72)).

## Componentes (scripts/hf3.py, versão dark)
Gancho datilografado, palavra-tela, empilhamento, placar de X (cartão de vidro + X cinza + bolinhas brancas), checks (círculo com borda dourada), conversão R$ → $ (ícones em traço fino), pílula de vidro, palavra riscada (risco #B3261E) que cai, barra de progresso dourada no topo.
Texto atrás da pessoa: Inter Black carvão #111214 (contraste com a janela clara), recorte RVM resnet50. Um por corte.
**Crédito:** nunca na abertura (lição 10); só no respiro final ("Gabriel Breier · segue pra mais", discreto) e no .txt.

## Som
- Entregas `_com-musica` (prévia) e `_sem-musica` (para pôr a música pelo app) e `_loop_sem-musica` (manual §7/§10).
- Música: as "slowed & reverb" que ele deixar em `C:\Cortes\sons\musicas\`. Enquanto a pasta não existir, a `_com-musica` usa a trilha própria (`_ferramentas\scripts\trilha2.py`, livre de direitos), a −22 dB da voz, com ducking e respiro musical na virada.
- Efeitos CC0 do sfx-kit só nos eventos (hit, whoosh, tick, knock, impacto grave).
- Master −14 LUFS, pico real ≤ −1 dBTP.
