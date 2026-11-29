# REF-003 — Análise forense de 5 cortes do TikTok

**Arquivos recebidos:** 5 vídeos baixados do TikTok (ssstik), guardados em `C:\referencias` (originais, não mexer) e copiados para `C:\Cortes\referencias\tiktok\`.
**Data da análise:** 28/11/2026
**Por que estes vídeos:** o dono considera os 5 excelentes em pelo menos um de quatro pontos: edição, criatividade, escolha do momento de fala e saber quanto cortar.
**Postura:** **não copiar, superar.** Cada vídeo foi separado em *excelente / fraco / como fazemos melhor*, com notas por quesito.

> Vídeos de terceiros, usados só para estudo. No repositório ficam só este texto e as transcrições (`transcricoes/REF-003-T0N.srt`).

---

## 0. Método e confiança

| O quê | Como | Cobertura |
|---|---|---|
| Fala | whisper.cpp large-v3-turbo, tempo por palavra (`-ml 1`) | 100% |
| 3 primeiros e 3 últimos segundos | **Todos os quadros** (30 fps), em folhas com o tempo carimbado | 100% nos 5 |
| Meio | 1 quadro a cada 0,5 s | 100% gerado; vi por inteiro T02–T05 e ~50% da T01 (folhas 1, 3, 6, 10) |
| Cortes | Detector de cena do FFmpeg (limiar 0,25) | 100% (subestima trocas dentro de moldura preta e trocas só de texto) |
| Volume | EBU R128 (LUFS, pico real) | 100% |
| Trilha | Volume da voz × volume nas pausas (janelas de 100 ms) + espectrograma de 3–15 s | 100% / amostra |

**Limites honestos:** eu não ouço o áudio. Sei **onde** há música (bandas tonais no espectrograma, pausas que não ficam silenciosas), não o estilo exato. Fontes de letra são identificadas pela aparência (hipótese). O nome do criador só é citado quando aparece no vídeo.

---

## 1. Números-chave

| | T01 | T02 | T03 | T04 | T05 |
|---|---|---|---|---|---|
| Tema | Sátira: o caso Vorcaro contado como "história da escola" | "Quais os bancos dos ricos?" | "Hábitos de pobreza" | "E se der certo?" (medo × pensar grande) | "16 coisas que você, adolescente, precisa fazer…" |
| Formato original | **16:9** (2560×1440) | 9:16 (576×1024) | **16:9** (1024×576) | 9:16 com o vídeo **16:9 numa moldura preta** | igual à T04 (mesmo criador/molde) |
| Duração | **162,0 s** | 61,9 s | 62,8 s | **44,3 s** | 73,9 s |
| Fala | 214 pal/min (narração) | 154 pal/min | 153 pal/min | 232 pal/min | 256 pal/min |
| Trocas de plano | 113 (**1 a cada 1,4 s**) | 0 (plano único) | 0 (plano único) | 23 detectadas + trocas de texto a cada ~0,5–1 s | 6 detectadas (subestimado) + texto a cada ~0,5 s |
| Loudness | −20,7 LUFS, pico −4,5 | −23,5 LUFS, pico −9,5 | −15,5 LUFS, **pico +0,4 (estoura)** | **−14,0 LUFS**, pico −2,6 | **−7,4 LUFS, pico +2,1 (estoura muito)** |
| Voz × pausas | 9,9 dB (trilha baixa, pausas mudas no fim) | 2,1 dB (ruído do carro + trilha) | 4,8 dB (trilha por baixo) | **−1,5 dB: a música é mais alta que a voz nas pausas** | sem pausas (voz contínua) |
| Trecho só de música | não | não | não | **3,0–8,6 s** (5,7 s de montagem) | ~3–9 s (montagem igual à T04) |
| Final | 2 s de preto mudo | fade para preto (0,4 s), **frase cortada** | fade (0,4 s) + marca do CapCut | **corte seco no clímax "querer!"** | bordão "Tá tudo no mindset", sem fade |

---

## 2. Vídeo a vídeo

### T01 — Sátira "O Vorcaro é o meu herói" (162 s, 16:9)

**Transcrição (resumo com tempos):** 0,07 "O Vorcaro é o meu herói." → 1,7 "Com só 12 bilhões de reais… mostrou pra gente quem são os vilões do Brasil" → 11,5 lista irônica do "básico para sobreviver" (festa de 200 milhões, modelo suíça, Coldplay) → 27,2 "Era uma vez uma escola chamada Brasil" → a fraude contada como venda de "ações-doce" e dívidas falsas para a cantina → 72,8 "com uma grande fortuna vem a Receita Federal" → 98–113 chantagem e prisão → 132 "Mas o nosso tempo acabou" → 137–152 fecho com tom de sermão → "me vendo essa caneta" (152,4) → cartões "COMPARTILHA!", "PENSE, ESTUDE E FAÇA!" e citação bíblica → preto.

**3 primeiros segundos (quadro a quadro):**
| Quadro | O que aparece | Som/fala |
|---|---|---|
| 0–1 (0,000–0,033) | Entrevistado em close, cenário azul de evento, imagem limpa e clara | voz entra em 0,07 s |
| 2 (0,067) | **A imagem escurece ~70% num quadro** e surge `"O` em branco itálico, à esquerda | "O" |
| 2–51 (0,07–1,70) | A citação se **datilografa palavra por palavra no tempo exato da fala**: `"O Vorcaro é o meu herói"`; **"meu herói" em laranja** (a ironia) | "O Vorcaro é o meu herói." |
| 52 (1,733) | **Quadro branco inteiro** (flash de 1 quadro) | — |
| 53–62 (1,77–2,07) | Corte para um meme (homem de terno aplaudindo, plateia) | "Com só" |
| 63 (2,10) | Meme escurece; **"12" gigante**, serifa itálica branca, centro-alto | "12" |
| 74 (2,47) | **"bilhões"** entra embaixo, mesma família | "bilhões de reais" |

**O que prende:** a contradição ("vilão" chamado de "herói") dita pela própria imagem do assunto, com a palavra irônica em outra cor. Em 2 s já há 3 estímulos (texto, flash, meme) e o número gigante.

**Meio (1 quadro/0,5 s, folhas 1, 3, 6 e 10):** troca de imagem a cada ~1,4 s. Linguagem mista: imagens de arquivo (Congresso, favela vista de drone, festa), **tipografia de tela cheia nas palavras-chave** ("Os *vilões* do Brasil." com "vilões" em itálico vermelho; "sobreviver."; "200"; "tudo."; "pegar *ele*."), **animação em giz no fundo preto** (a "barraca Doces Master", fila de clientes, o personagem pensando em fechar negócio com a cantina), **prints de manchete** reais e memes de filmes. Palavras desenhadas na animação ("Dani" com seta amarela, "Anota uns doces aí pra nóis!"). Cada imagem ilustra a frase exata em que aparece.

**Legenda:** não há legenda contínua. Há **tipografia editorial** só nas palavras-chave: mistura de sans grotesca pesada (minúscula, ponto final grande: "vorcaro.", "tudo.") com serifa itálica fina para a palavra emocional. Bonita, mas o espectador sem som perde ~70% da fala.

**Som:** narração do criador, trilha baixa (~10 dB abaixo da voz) e efeitos de filme. −20,7 LUFS: **baixo** para o TikTok (o app sobe, mas sem compressão a voz fica fraca).

**Últimos 3 s:** citação "Pois que aproveita ao homem ganhar o mundo inteiro…" sobre preto (2:38–2:40,6), depois **~1,4 s de preto e silêncio total**. Não há loop.

**Seleção do trecho:** é conteúdo original (não é corte). Começa com a frase mais forte e fecha com chamada. 162 s é longo, mas sustentado por troca de imagem a cada 1,4 s e por uma história com começo, meio e fim.

| Excelente (adotar) | Fraco (não copiar) | Como fazemos melhor |
|---|---|---|
| Gancho = frase de contradição dita pelo próprio assunto, **datilografada no tempo da fala**, com a palavra irônica em cor | Formato 16:9 num app vertical: ~45% da tela vazia | Gancho datilografado em **tela cheia 9:16**, Inter Black grande (≥96 px), palavra-chave em dourado itálico, **escurecendo o próprio criador** (não precisa de meme) |
| **Número vira tela** ("12 / bilhões" gigante sobre a imagem escurecida) | Sem legenda contínua: quem assiste mudo perde a história | Legenda contínua (karaokê dark) **+** "palavra-tela" só nas 2–4 frases mais fortes, com a legenda saindo enquanto ela está na tela |
| Troca de imagem a cada ~1,4 s, sempre ilustrando a frase exata | Final com 1,4 s de preto mudo: espectador sai | Fim na frase-punchline; versão loop com corte seco; versão final com 0,5 s de respiro e fade curto |
| Mistura de linguagens (arquivo, giz, manchete, tipografia) | −20,7 LUFS; misturas de qualidade de imagem | −14 LUFS; todo elemento na mesma família visual |
| Flash branco de 1 quadro como "pontuação" | Cartões de CTA longos no fim ("COMPARTILHA!", citação) | No máximo 1 pílula curta de crédito, dentro do respiro |

### T02 — "Quais os bancos dos ricos?" (61,9 s, selfie no carro)

**Transcrição:** 0,26 "Quais os bancos dos ricos?" (pausa 0,42) → "Muita gente me perguntou…" → 7,8 "não é o Nubank, de forma nenhuma" → "fintech… não" → 24,8 "O primeiro… é o Citibank" → 38,9 "precisa ter no mínimo 10 milhões de dólares líquidos" → 52,2 "O segundo, o Banco Safra" → 56,9 "eles têm operação internacionais" → **corta no meio da explicação**.

**3 primeiros segundos:** quadro 0 = rosto em movimento, boca aberta, mão na frente (já falando); **nada escrito até 0,5 s**; em 0,50 surge "QUAIS" em **serifa fina maiúscula, branca, pequena (~4% da altura)**, no peito, sobre a logo da camiseta; "OS", "BANCOS" se empilham; em 2,0 troca para "dos" em sans minúscula fina. Sem som de entrada; ruído do carro do começo ao fim.

**Meio:** **plano único**, nenhum corte, nenhum zoom, pausas de até 1,56 s mantidas. A única variação é a legenda: palavras se acumulam (máquina de escrever), alternando serifa MAIÚSCULA (palavras de ênfase: "NUBANK", "BANK GENTE", "LÍQUIDO", "PORQUE ELE") e sans minúscula fina (o resto).

**Últimos 3 s:** "ELES TEM OPERAÇÃO" → "internacionais" → **fade para preto em 0,4 s** (61,47–61,87) com a frase ainda no ar.

**Seleção do trecho:** gancho bom (pergunta que o público já tem). Mas o recorte **termina no meio do item 2**: é isca de "parte 2", que gera comentário, mas frustra.

| Excelente | Fraco | Como fazemos melhor |
|---|---|---|
| Pergunta-gancho em 0,3 s, que é a dúvida do público | Legenda minúscula, fina, sobre a logo da camiseta, ilegível no celular | Pergunta-gancho **na tela no quadro 0**, grande, e legenda karaokê dark ≥ 74 px fora da roupa estampada |
| Contraste "não é o Nubank" (nome conhecido negado) | Pausas de até 1,5 s, "gente" e repetições mantidas | Pausas cortadas para 60–120 ms; repetições fora |
| Ênfase por troca de fonte nas palavras fortes (ideia boa) | Duas fontes sem regra, alinhamento torto | **Uma** família (Inter) e a ênfase por itálico + cor só na palavra-chave |
| Promessa de lista ("o primeiro…", "o segundo…") | Plano único sem nenhum movimento; −23,5 LUFS | Algo muda a cada 1,5–3 s (punch-in, número na tela); −14 LUFS |
| | Termina no meio do raciocínio | Se houver série, terminar numa **frase completa** que abre a próxima ("…e o segundo é o que ninguém conta") |

### T03 — "Hábitos de pobreza" (62,8 s, 16:9 no carro)

**Transcrição:** 0,00 "Hábito de pobreza, gastar muito." → mais 3 "Hábito de pobreza, …" (anáfora) → 20,4 "Tudo isso aí, gente, é hábito." → 22,7 crenças × hábitos → 32,5 "os hábitos… são programas automáticos dentro da nossa mente" → 44,9 "os hábitos são os tijolos…" → 49,9 "vamos construir hábitos de rico" → 59,5 "Passo para transformar a sua mente…".

**3 primeiros segundos:** **quadro 0 é preto** e a imagem sobe de um fade de 0,2 s (0,00–0,20). A primeira palavra "HÁBITO" aparece em 0,13 s, ainda no escuro. Legenda: **1 palavra por vez, caixa alta, Montserrat/Poppins Black branca (hipótese), sem contorno**, embaixo, centralizada. Cor geral puxada para laranja/teal.

**Meio:** plano único, 16:9. A legenda troca a cada palavra (~0,3–0,4 s), o que dá ritmo. Palavras longas ("DESNECESSÁRIA", "APERFEIÇOAR") **encostam ou saem da borda de baixo**.

**Últimos 3 s:** "PRÓSPERA" → fade para preto (62,27–62,60) → **marca "CapCut"** no quadro final.

**Seleção:** a anáfora "Hábito de pobreza, X" é um gancho de lista forte. Mas o trecho **começa e termina dentro de uma série** ("primeiro foi para as crenças, agora são os hábitos"; "Passo para…"): não se sustenta sozinho.

| Excelente | Fraco | Como fazemos melhor |
|---|---|---|
| Anáfora ("Hábito de pobreza, …" × 4) = ritmo de lista sem gráfico | Quadro 0 preto + fade de entrada (contraria a lição 1) | Quadro 0 com imagem e texto; nada de fade de entrada |
| 1 palavra por vez dá velocidade de leitura | Legenda cortada pela borda; sem destaque; caixa alta lê devagar | Karaokê dark: 2–4 palavras, 1 palavra-chave em destaque, área segura medida |
| | 16:9 com faixas; cor alaranjada artificial; pico +0,4 dBTP (estoura) | 9:16 com reenquadramento no rosto, cor natural, pico ≤ −1 dBTP |
| | Começa e termina no meio de uma série | Trecho que se entende sozinho; se for parte de série, pílula de contexto curta |
| | Marca do CapCut no fim | Nenhuma marca de ferramenta |

### T04 — "E se der certo, porra?" (44,3 s, 16:9 em moldura preta)

**Transcrição:** 0,00 "Ah, mas eu tenho medo de não dar certo." 1,92 "E se der certo, porra?" → **5,7 s só de música** (3,0–8,6) → 8,6 "Para de ficar com medo de algo que nem aconteceu" → "Se der certo, você vai mudar a sua vida…" → "…seus bisnetos vão lembrar de você" → 18,8 "O mesmo trabalho que dá de pensar pequeno, dá também de pensar grande" → 24,1 trio "Qual é o seu maior sonho? Pensa nele vezes 10" (×3) → 35,6 "Trabalho, trabalho, trabalho, dinheiro, dinheiro, dinheiro." → 42,7 "Tá tudo no mindset, é só querer, porra."

**3 primeiros segundos:** quadro 0 já é o criador falando, boca aberta, gesto amplo; o vídeo 16:9 tem **cantos arredondados** e fica numa moldura preta (topo e base pretos). Em 0,2 s surge um adesivo de texto "ah mas" inclinado, que **troca de cor a cada ~6 quadros** (branco → vermelho → amarelo), à esquerda do rosto. Em 2,0 s "E se der certo p\*rr" em letra de mão, com "p\*rr" em vermelho. A objeção do público dita **na voz do criador** e respondida em 2 s.

**Meio:** em 3,0 s cai numa **montagem só de música** (5,7 s): notas de dólar em close (50, 10, 20) com cortes ritmados, carro esportivo, cena de filme de escritório em P&B, recortes rasgados ("colagem"). Depois volta à fala com legenda **pequena no canto inferior esquerdo**, palavra-chave colorida (ciano "certo", magenta "medo", amarelo "RICO" em letra cursiva). Truques: o trio "Pensa nele **vezes 10**" mostra **"1" → "10"** brilhando no peito e uma nota de 10 dólares; "Trabalho / Trabalho / Trabalho" e "DINHEIRO ×3" **empilhados em tela cheia**; "de pensar **GRANDE**" com a última palavra em letra alta e fina.

**Últimos 3 s:** montagem acelerada em P&B (rosto de presidente da nota invertido, retratos), **uma palavra gótica amarela por imagem** no tempo da fala: "tá" → "no" → "mindset" → "é" → "só" → "querer!" (a palavra final entra com uma cortina branca). **Termina seco em "querer!"**: sem respiro, sem fade. Quem chega ao fim cai de volta no "Ah, mas eu tenho medo…", e a emenda funciona como loop.

**Som:** **a música é mais alta que a voz nas pausas** (−1,5 dB); trecho de 5,7 s só de música logo depois do gancho. Master em −14,0 LUFS (certo), pico −2,6.

**Seleção:** 44 s, uma ideia só, com escada de intensidade (objeção → resposta → visão → ordem → bordão). Começa numa frase completa (a objeção) e termina no bordão. **É o melhor "quanto cortar" das cinco.**

| Excelente | Fraco | Como fazemos melhor |
|---|---|---|
| Gancho = **objeção do público na boca do criador**, respondida em 2 s | Moldura preta: o vídeo usa ~45% da tela | Tela cheia 9:16; a objeção vira "palavra-tela" no quadro 0 |
| **Repetição vira imagem** ("Trabalho ×3" empilhado; "1 → 10") | Legenda pequena no canto, fontes demais (cursiva, gótica, letra de mão) | Uma família; a repetição empilhada em Inter Black; números com contador |
| Fim seco no clímax = loop natural | 5,7 s sem fala logo no começo (arriscado para retenção) | **Respiro musical de 0,6–1,0 s** só na virada principal, nunca nos primeiros 5 s |
| Música presente e emocional; −14 LUFS | Cenas de filmes de terceiros (risco de direitos) | Nada de filme de terceiros; só o vídeo do criador, gráficos nossos e trilha própria |
| Duração 44 s com escada de intensidade | Adesivo piscando de cor sem motivo | Cada animação com um motivo (palavra falada, número, virada) |

### T05 — "16 coisas que você, adolescente, precisa fazer…" (73,9 s, mesmo molde da T04)

**Transcrição:** 0,0 "16 coisas que você, adolescente, precisa fazer pra ser o primeiro milionário da família" → itens numerados em ritmo de metralhadora (256 pal/min): "Primeiro, para de reclamar…", "Para com a pornografia", "Guarde no mínimo 50%…", "…quem conecta ganha dos dois lados", "Décimo, você não tem falta de tempo, você tem falta de prioridade"… → "Dezesseis, esteja sempre ligado a Deus" → 71,1 "Tá tudo no mindset, é só querer."

**3 primeiros segundos:** quadro 0 = criador sorrindo e apontando para a câmera (vídeo 16:9 com cantos arredondados na moldura preta). Texto "16 Coisas que você" **pequeno e cinza** no canto superior esquerdo do quadro (ilegível em miniatura). Em 2,5 s "PRIMEIRO MILIONÁRIO" em amarelo com brilho. Em 3,5 s começa a mesma montagem de notas/carro/P&B da T04.

**Meio:** a legenda é um **marcador de capítulo** ("1. Para de reclamar", "9. Aprenda a vender") em **serifa amarela pequena** no canto inferior esquerdo, mais palavras soltas brancas finas espalhadas. É o recurso certo (o espectador sabe em que item está), mas o tamanho torna ilegível.

**Últimos 3 s:** "Tá tudo no mindset" com a **fonte trocando a cada 1–2 quadros** (efeito de "embaralhar fontes"), depois as letras se desfazem; termina no rosto sorrindo, sem fade. Bordão = assinatura da marca (o mesmo da T04).

**Som:** **−7,4 LUFS com pico +2,1 dBTP**: estourado, com distorção provável. Música alta o tempo todo.

**Seleção:** lista numerada com promessa clara no título ("16 coisas", "primeiro milionário da família"). Denso demais: 16 itens em 74 s, nenhum com tempo de respirar.

| Excelente | Fraco | Como fazemos melhor |
|---|---|---|
| Promessa numerada no gancho (curiosidade de completar a lista) | Texto do gancho pequeno e cinza | Promessa numerada em **palavra-tela** no quadro 0 |
| Marcador de capítulo persistente ("9. Aprenda a vender") | Ilegível (serifa fina amarela pequena) | Contador "n de N" grande e discreto no topo + o item em pílula ≥ 56 px |
| Bordão de assinatura no fim | Fontes embaralhando a cada quadro (cansa) | Assinatura = crédito do criador + frase final dele, com uma única animação limpa |
| | −7,4 LUFS e pico +2,1: áudio estourado | −14 LUFS, pico ≤ −1 dBTP, sempre medido |
| | 16 itens sem respiro | Lista de no máximo 3–5 itens por corte, cada um com sua imagem |

---

## 3. Notas por quesito (1 a 10)

| Quesito | T01 | T02 | T03 | T04 | T05 | **Melhor ref.** | **Nossa meta** |
|---|---|---|---|---|---|---|---|
| Gancho | **9** | 8 | 6 | **9** | 8 | 9 (T01, T04) | ≥ 9,5 |
| Seleção do trecho / quanto cortar | 8 | 6 | 5 | **8,5** | 7 | 8,5 (T04) | ≥ 9 |
| Ritmo | **9** | 4 | 6 | **9** | 8 | 9 (T01, T04) | ≥ 9 |
| Legenda | **7** | 4 | 5 | 6 | 5 | 7 (T01) | ≥ 8,5 |
| Motion e criatividade | **10** | 3 | 3 | 9 | 7 | 10 (T01) | ≥ 9 (ver nota) |
| Som | 6 | 4 | 5 | **7** | 3 | 7 (T04) | ≥ 8 |
| Começo | **9** | 7 | 3 | 8,5 | 7 | 9 (T01) | ≥ 9,5 |
| Fim | 5 | 5 | 4 | **9** | 8 | 9 (T04) | ≥ 9 |
| Acabamento | **8** | 4 | 4 | 6 | 5 | 8 (T01) | ≥ 9 |

**Nota honesta sobre "motion e criatividade" da T01 (10):** é um vídeo-ensaio produzido do zero, com animação desenhada, imagens de arquivo e roteiro próprio. Um corte de um plano fixo de um criador não tem esse material. Num corte nosso, o teto realista é **9–9,5** (palavra-tela, gráficos ligados à fala, texto atrás da pessoa). Medimos contra a T04, que é a referência do mesmo tipo (pessoa falando + edição).

---

## 4. Síntese: o que TODOS fazem (regra) × o que é opção

**Regra (as 5 fazem):**
1. **A primeira palavra é o gancho.** Nenhuma começa com "olá", contexto ou respiração. A fala começa em ≤ 0,26 s.
2. **Texto sincronizado com a voz palavra a palavra.** Todas têm algum texto que aparece exatamente quando a palavra é dita (datilografia, 1 palavra por vez, karaokê). Nenhuma usa bloco de legenda que aparece de uma vez.
3. **Uma ideia por vídeo**, com estrutura reconhecível em 3 s: contradição (T01), pergunta (T02), anáfora (T03), objeção (T04), lista numerada (T05).
4. **Ênfase tipográfica na palavra-chave** (cor, itálico, troca de fonte ou tamanho).
5. **Nenhuma tem tela realmente parada** quando há edição; quando não há (T02, T03), é justamente o que mais pesa contra elas.

**Opção criativa (só algumas):**
- Palavra/número em tela cheia (T01, T04).
- Montagem só de música (T04, T05). Arriscada: funciona como "respiro" emocional, mas no começo gasta 5 s sem fala.
- Fim seco em loop (T04, T05) × fade (T02, T03) × cartão de CTA (T01). **Os dois melhores fins são secos no clímax.**
- Moldura 16:9 dentro do 9:16 (T04, T05): é estética "cinema", mas desperdiça metade da tela. **Não adotamos.**

**O que mais separa as boas das fracas:** densidade de estímulo (T01/T04: 1 troca a cada ~1–1,5 s; T02/T03: zero) e o fim (clímax seco × fade no meio da frase).

## 5. O que muda em vídeo curto (REF-003) em relação às REF-001 e REF-002

| Ponto | REF-001 / REF-002 (aulas longas 16:9) | REF-003 (cortes curtos 9:16) |
|---|---|---|
| Abertura | Até 1:48 de vitrine antes da explicação | **O gancho é a primeira frase**, em ≤ 0,3 s |
| Densidade | Partes com 90 s sem mudar nada | 1 mudança a cada 1–3 s **o vídeo inteiro** |
| Texto | Legenda opcional; gráficos explicam | **Texto sincronizado é obrigatório**; o vídeo precisa funcionar sem som |
| Música | Só na abertura | Do quadro 0 ao fim, mais presente (até mais alta que a voz nas pausas, na T04) |
| Fim | Chamada para a próxima aula | Clímax e corte seco (loop) ou bordão |
| Duração | 8–25 min | 44–74 s nas melhores (a T01, com 162 s, só se sustenta por ser roteiro original) |
| Componentes | Waffle, mural, agenda (didáticos) | **Palavra-tela, repetição empilhada, número que cresce, objeção na tela**: menos diagrama, mais emoção |

## 6. As 5 descobertas mais importantes

1. **Gancho falado + escrito ao mesmo tempo.** As melhores escrevem a primeira frase no ritmo da voz, grande, com a palavra contraditória em cor. Um título estático no topo (o que fizemos no v2) é mais fraco.
2. **Densidade de 1 estímulo a cada ~1,5 s** separa as excelentes das fracas. Não é efeito por efeito: cada troca ilustra a palavra dita.
3. **"Palavra-tela":** nas 2–4 frases mais fortes, a palavra ou o número ocupa a tela (T01 "12 bilhões", T04 "Trabalho ×3"). É o recurso de maior impacto e quase não custa.
4. **Fim seco no clímax** (T04) segura e gera loop; fade com a frase pela metade (T02, T03) é o pior final.
5. **Ninguém acerta a legenda:** todas são pequenas, finas, cortadas ou poluídas. A nossa vantagem mais clara é a legenda (karaokê dark, ver `C:\Cortes\marca\identidade.md`) somada ao áudio medido (duas das cinco estouram).
