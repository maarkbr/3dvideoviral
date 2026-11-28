# PADRÃO DE EDIÇÃO — REFERÊNCIA 003 (cortes curtos 9:16)

Extraído de [REF-003-analise.md](REF-003-analise.md) (5 cortes do TikTok). **Escrito no nosso jeito, não como cópia.**
Soma-se ao [MANUAL-DO-EDITOR.md](MANUAL-DO-EDITOR.md) e aos PADRAO-REF-001/002. Em vídeo curto, **este padrão manda** onde houver conflito com as REF-001/002. Nada aqui anula o manual nem as [licoes.md](licoes.md).

**Identidade:** DARK RICO (§5A do manual): preto/carvão, branco quente #F2F0EA, **um único acento dourado** (#C9A45C, brilho #E8CF8F); vermelho escuro #B3261E só para perda/erro real. Todas as cores deste padrão seguem essa paleta.

**Regra de ouro:** mais efeito não é melhor. Superar = mais clareza, mais retenção e mais acabamento. Cada elemento precisa responder "qual palavra ele ilustra?".

---

## 1. Gancho (0 a 2 s)

1. A **primeira palavra falada é o gancho**: contradição, objeção do público, pergunta que o público já tem, número chocante ou promessa numerada. Se o trecho não tem uma frase assim no começo, **não é um bom trecho** (ou pode-se trazer a frase mais forte para o início, sem mudar o sentido).
2. **Gancho escrito no ritmo da voz** ("datilografado"): a frase de abertura aparece palavra por palavra, no tempo exato de cada palavra, **grande** (Inter Black 96–120 px), sobre o próprio criador **escurecido 45–55%** (não preto). A palavra contraditória/chave em **dourado itálico** (#E8CF8F), só se carregar a ideia.
3. Quadro 0: rosto com olhos abertos e boca no começo da sílaba, punch-in 1,12 → 1,0 em 350 ms, hit curto e música já tocando. A voz entra em ≤ 0,10 s.
4. O gancho sai em blur quando a frase termina (≤ 2,2 s) e a legenda assume **sem sobreposição**.
5. **Sem crédito na abertura** (lição 10): o crédito vai discreto no respiro final e no .txt do post.

## 2. Seleção do trecho e quanto cortar

- **Duração-alvo: 35 a 50 s** (as melhores têm 44 s). Até 60 s só se cada 10 s tiver uma nova virada. Acima disso, cortar.
- O trecho é **uma ideia só**, com escada de intensidade: gancho → prova/exemplo → virada → **punchline**.
- **Começa numa frase completa e forte; termina na punchline** (a frase mais "compartilhável"). Tudo o que vem depois da punchline sai, mesmo que seja bonito.
- Cortar: repetições, "gente/né/tipo", recomeços, explicações que repetem a anterior, e frases de transição ("então", "vamos lá"). Teste: "se eu tirar esta frase, o espectador perde alguma coisa?" Se não, sai.
- Nunca terminar no meio do raciocínio (erro da T02/T03). Se o assunto for série, terminar numa frase completa que abra a próxima.
- Lista: no máximo 3–5 itens por corte (a T05 tem 16 e nenhum respira).

## 3. Ritmo

- **Um estímulo a cada 1,5 a 2,5 s, o corte inteiro.** Estímulo = punch-in/zoom da câmera, palavra-tela, pílula, número, ícone, troca de fundo. A legenda não conta como estímulo.
- Câmera: alternar 1,00 / 1,14 nas emendas (punch-in seco) e usar **1 zoom lento** (1,0 → 1,06 em 2–3 s) nas frases emocionais.
- **Palavra-tela (novo, o recurso principal):** nas 2 a 4 frases mais fortes, a palavra ou número ocupa a tela em Inter Black 150–220 px, sobre o criador escurecido (ou atrás dele, 1 vez por corte com recorte RVM). Duração 0,6–1,4 s, entrada em mola (escala 1,25 → 1,0 em 220 ms), saída com blur. A legenda some enquanto a palavra-tela está na tela.
- **Repetição vira empilhamento**: frases com repetição ("não tem, não tem…", "trabalho, trabalho…") empilham a palavra na tela a cada vez que é dita.
- Modo "palco" (rosto vira cartão) no máximo **1 vez por corte**: o rosto em tela cheia é o que segura a atenção.
- Gráficos: **texto mínimo de 56 px** (nada de rótulos de 30 px). Se não cabe em 56 px, o gráfico está com texto demais.
- **Respiro musical**: no máximo 1 por corte, 0,5–0,9 s na virada principal, sem fala, com a música subindo. Nunca nos primeiros 5 s.

## 4. Legenda (karaokê dark, ver `C:\Cortes\marca\identidade.md` e §6 do manual)

- Inter Black 74 px, branca, sombra suave dupla (0 3 3 rgba(0,0,0,.35) e 0 8 26 rgba(0,0,0,.5)). **Sem caixa** e sem contorno grosso.
- 2 a 4 palavras por vez; o grupo entra junto (150 ms, mola) com as palavras **ainda não faladas em branco a 55%**, e cada palavra **acende a 100% no instante em que é dita** (±2 quadros).
- **Palavra-chave**: Inter Black *Italic*, dourado #E8CF8F com brilho suave, 86 px, pulo 1,0 → 1,06. **No máximo 1 por frase** e só se carregar a ideia (número, conceito, promessa). Na dúvida, branco.
- Centro em y ≈ 1380 (fora dos 20% de baixo e dos 12% da direita), nunca sobre logo/estampa da roupa. Máximo 2 linhas.
- Se o fundo atrás da legenda ficar claro, acrescentar uma sombra radial escura e suave (rgba(0,0,0,.35), 600×220 px, blur 40 px). Nunca uma caixa.
- Caixa alta só na palavra-tela. Em caixa alta, `line-height` ≥ 1,15 (o til de "AÇÕES" foi cortado no teste com 1,05).

## 5. Som

- Entregar **`_com-musica`** (prévia) e **`_sem-musica`** (para pôr a música pelo app; músicas comerciais não ficam livres por estarem baixas). Na `_com-musica`: as músicas "slowed & reverb" de `sons\musicas\` (ou a nossa trilha própria enquanto não houver), **−22 dB abaixo da voz** (faixa do manual: −20 a −26) com ducking, subindo no respiro musical e no respiro final.
- Efeitos: hit no quadro 0; whoosh curto na entrada de cada palavra-tela; pop discreto em pílula/número; impacto grave na palavra-tela mais forte. **Nada de efeito em cada palavra da legenda.**
- Master −14 LUFS, pico real ≤ −1 dBTP, medido (duas das cinco referências estouram o pico).

## 6. Começo e fim

**Começo:** ver §1. Nada de fade de entrada, nada de quadro preto (erro da T03).
**Fim:**
- A última fala é a **punchline**, e ela vira palavra-tela ou ganha a palavra-chave em destaque.
- **Versão `_loop` (recomendada para TikTok e Reels):** corte seco 0,25–0,35 s depois da última sílaba, câmera voltando ao enquadramento do quadro 0, música cortada no fim do compasso. Quem chega ao fim cai no gancho de novo (como a T04).
- **Versão final (YouTube Shorts e arquivo):** respiro de 0,5–0,7 s com push-in lento, crédito, fade de vídeo 0,35 s e de áudio 0,8 s (lição 2).
- Nada de cartão de CTA longo, de preto mudo ou de marca de ferramenta.

## 7. Criatividade (com motivo)

| Situação na fala | Nossa imagem |
|---|---|
| Contradição/ironia | Palavra-tela com a palavra irônica em dourado itálico |
| Número | Contador grande que cresce (0 → N em 500 ms) e assenta com pop |
| Objeção do público ("ah, mas…") | Pílula "voz do público" (cinza, itálico) que é riscada quando ele responde |
| Repetição | Empilhamento da palavra a cada vez que é dita |
| Negação ("não tem") | X cinza em traço fino que carimba o item, em cartão de vidro escuro (≥ 56 px); placar de bolinhas brancas |
| Virada ("mas", "sobre o quê?") | Tela limpa por 0,5–0,9 s com a pergunta grande + respiro musical |
| Punchline | Palavra-tela ou texto atrás da cabeça (1 por corte) |

## 8. Erros a evitar (vistos nas referências e no nosso v2)

- Vídeo 16:9 com faixas ou moldura preta (T01, T03, T04, T05).
- Legenda pequena, fina, cortada pela borda ou sobre estampa (T02, T03, T05).
- Quadro 0 preto com fade de entrada (T03).
- Terminar no meio da frase ou com preto mudo (T01, T02, T03).
- Fontes demais ou trocando de fonte sem motivo (T04, T05).
- Áudio estourado ou baixo demais (T05 +2,1 dBTP; T02 −23,5 LUFS).
- Cenas de filme de terceiros (T04, T05).
- Transcrição desalinhada: conferir que ≥ 95% das palavras caem sobre voz; se não, retranscrever o trecho com `-nfa -dtw` (ver lição 13).
- **Nossos (v2):** título-gancho estático e pequeno; 16–20% das palavras da legenda fora de sincronia (transcrição desalinhada); rótulos de gráfico de 30 px; legenda em caixa branca que parece interface; palco 3 vezes no mesmo corte; trechos de 4–9 s só com legenda; fim em palavra fraca ("infelizmente").

## 9. Como superamos as referências (antes × depois)

| Quesito | Melhor referência (nota) | O que ela faz | O nosso jeito |
|---|---|---|---|
| Gancho | T01 / T04 (9) | Citação datilografada sobre imagem escurecida; objeção do público | Datilografado em **tela cheia 9:16**, 92–124 px, sobre o **próprio criador** escurecido, palavra-chave dourada, hit + punch-in no quadro 0, sem crédito por cima |
| Seleção | T04 (8,5) | 44 s, uma ideia, escada até o bordão | 35–50 s, teste "tirar a frase", termina na punchline, nunca no meio |
| Ritmo | T01 / T04 (9) | Troca a cada ~1,4 s com imagens de terceiros | Estímulo a cada 1,5–2,5 s **só com material próprio** (câmera, palavra-tela, gráfico), cada um preso a uma palavra |
| Legenda | T01 (7) | Tipografia editorial só nas palavras-chave, sem legenda contínua | Legenda contínua karaokê dark (55% → 100%, 1 dourada por frase) **+** palavra-tela nas frases fortes |
| Motion e criatividade | T01 (10) / T04 (9) | Animação desenhada, colagem, empilhamento | Empilhamento, contador, palavra-tela, texto atrás da pessoa, sem filme de terceiros |
| Som | T04 (7) | Música alta e emocional, −14 LUFS | Música a −22 dB com ducking e respiro musical na virada, versão sem música para o app, −14 LUFS / ≤ −1 dBTP medido |
| Começo | T01 (9) | Imagem escurece no quadro 2 e o texto começa | Imagem + texto **no quadro 0**, voz em ≤ 0,10 s |
| Fim | T04 (9) | Corte seco no clímax | Loop seco na punchline (TikTok/Reels) **e** versão com respiro e fade (Shorts) |
| Acabamento | T01 (8) | Tipografia caprichada, mas 16:9 e áudio baixo | 9:16 nativo, tratamento dark (escurecido, vinheta, grão 5%), uma família tipográfica, área segura medida, master medido |
