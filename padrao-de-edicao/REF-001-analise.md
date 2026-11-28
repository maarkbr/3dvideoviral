# REF-001 — Análise forense

**Vídeo:** "Editar vídeo com Claude: a IA editou esse vídeo e eu te ensino", de Rob Boliver (YouTube)
**Arquivo recebido:** 1280×720, 30 fps, H.264 + AAC 44,1 kHz estéreo, 8:03 (483,5 s), 22 MB
**Formato:** vídeo longo 16:9, tutorial falado, apresentador + quadros explicativos + gravação de tela
**Data da análise:** 28/11/2026

> Este é um vídeo de terceiros, usado só como estudo. Nada dele foi copiado para cá além da transcrição (texto) e de medidas.

---

## 0. Como analisei e qual é a confiança

| O quê | Como | Cobertura |
|---|---|---|
| Visão geral | 1 quadro a cada 2 s, em folhas com o tempo carimbado | 100% do vídeo (242 quadros) |
| Transições e animações | Quadro a quadro, a 5–10 quadros por segundo | 14 trechos: abertura, 0:21, 0:31, 0:35, 0:40, 0:48, 0:53, 1:29, 1:33, 1:59, 2:15, 2:42, 7:39, 7:40 |
| Cortes grandes | Detector de mudança de cena do FFmpeg (limiar 0,25) | 41 trocas de cena |
| Fala | Transcrição com whisper.cpp (large-v3-turbo), com tempos | 100% (1.619 palavras) |
| Volume | Medidor EBU R128 (o padrão de loudness) | 100% |
| Pausas | Detector de silêncio a −70 dB, mínimo de 30 ms | 100% |
| Efeitos sonoros | Espectrograma em volta de 12 transições | Amostragem |
| Cor e layout | Medição de pixels em 3 quadros-tipo | Amostragem |

**Limites honestos:**
- Não vi todos os 14.500 quadros um por um. Vi 1 a cada 2 s no vídeo todo e todos os quadros nos trechos de transição.
- Eu não ouço o áudio. Os efeitos sonoros foram identificados pelo **desenho do som** (espectrograma). Consigo dizer *onde* há um "whoosh" e que não há trilha, mas não consigo dizer o timbre exato nem de que biblioteca vem.
- A fonte exata, as curvas de animação e o programa usado são **hipóteses**, deduzidas pela aparência. O próprio vídeo diz que foi editado com Claude + whisper.cpp + FFmpeg + HyperFrames, e o visual é compatível com isso (animação em HTML), mas não tenho o projeto original.
- O arquivo é 720p com bitrate baixo (244 kb/s de vídeo). Detalhes finos (grão, nitidez real, cor exata) ficam mascarados pela compressão.

---

## 1. Números-chave

| Medida | Valor | O que significa |
|---|---|---|
| Velocidade da fala | **~201 palavras/min** | Muito acima da fala natural (~140–160). Sinal de cortes agressivos de pausa |
| Pausas cortadas | **193 vazios de silêncio digital** (~24/min), mediana de 57 ms, máximo de 261 ms | Cada respiro e hesitação foi removido. Entre as frases sobram de 50 a 100 ms |
| Trilha de fundo | **Nenhuma** | Nos vazios entre frases o som cai a silêncio absoluto (−120 dB) |
| Loudness | **−19,6 LUFS**, LRA 2,0 LU | Voz muito comprimida e estável. Para o YouTube eu entregaria em −14 LUFS |
| Efeitos sonoros | Um **whoosh** (ruído largo de ~0,3–0,5 s) em cada cartão de capítulo | Som só nas viradas de seção, não em todo elemento |
| Tempo do rosto em tela cheia | **~22%** (~105 s) | 78% do tempo é quadro explicativo ou tela, com o rosto num quadrinho |
| Trocas de "cena" grandes | 41 (mediana de 8,3 s por plano) | Dentro de cada plano o conteúdo se mexe a cada 1–3 s |
| Imagem do rosto | Brilho médio 62/255, saturação média 8 | Imagem escura (low-key) e dessaturada, com acentos de verde e azul no cenário |

---

## 2. Linha do tempo técnica

| Tempo | O que acontece | Técnica | Objetivo | Como reproduzir |
|---|---|---|---|---|
| 0:00–0:00,5 | Começa direto na fala ("Você já deve ter visto…"), sem logo nem vinheta | Abertura a frio | Não dar nenhum segundo para o espectador sair | Primeiro quadro = primeira palavra |
| 0:00,5–0:01,0 | Sobe um **lower third** no canto inferior esquerdo: rótulo pequeno "PASSO A PASSO", título "Edite vídeos com **IA**" (IA em ciano) e subtítulo "Claude ou Codex · ferramentas grátis" | Caixa escura com borda ciano fina e brilho. Primeiro entra a caixa vazia (0,5 s), depois o texto aparece por opacidade (0,6–0,8 s) | Dizer em 1 s o que é o vídeo e o que se ganha (grátis) | HyperFrames: div com borda de 1 px, `box-shadow` ciano e `backdrop-filter`. Entrada em 2 tempos: caixa e depois texto, ~250 ms cada |
| 0:00,6–0:02 | **Quatro cartões flutuam em volta da cabeça** (exemplos de vídeos editados: vertical azul, horizontal rosa "DAY", cartões de capítulo "02 As ferramentas" e "04 O primeiro vídeo") | Entrada escalonada, ~100 ms entre cartões. Cada cartão girado alguns graus em 3D (perspectiva) e com sombra. Ficam presos no lugar enquanto o apresentador se mexe | Mostrar o resultado (prova) antes de explicar. "Você já deve ter visto **vários desses vídeos**": a imagem é a frase | Cartões com `transform: perspective() rotateY/rotateZ`, `translate` com mola e atraso escalonado |
| 0:02–0:09 | Os cartões **tocam conteúdo**: relógio girando, contador "06→30 minutes", um título "CRAZIEST PARK", "CLAUDE"… Aparecem etiquetas "animações", "legendas" e "efeitos sonoros" **na palavra falada** | Etiquetas em pílula (borda ciano) sincronizadas com cada palavra da fala | Ilustrar a lista falada item por item | Etiqueta entra no tempo da palavra (tempo do whisper), com escala 0,9→1 e opacidade |
| ~0:11 | Os cartões somem com desfoque + opacidade | Saída com blur | Limpar a tela quando o assunto muda ("Pois é, muita gente mostra…") | `filter: blur(0→12px)` + `opacity` em ~300 ms |
| 0:11–0:21 | Só o rosto. Jump cuts a cada ~1,5–3 s, **alternando aberto e fechado** (~100% e ~115–125%) e deslocando o enquadramento para a esquerda e para a direita | Punch-in (aproximação no corte) | Esconder o salto do corte de pausa e manter o olho ativo sem nenhum gráfico | No corte, alternar escala 1,0 e 1,18 e mover o centro alguns % |
| 0:21,3–0:21,7 | "Então no vídeo de hoje…": o rosto dá um **zoom rápido**, a imagem **encolhe para um quadrinho vertical à direita** com desfoque de movimento, e entra o **palco**: fundo claro quadriculado, cartão escuro grande à esquerda e o apresentador num quadrinho 9:16 | Transição de layout (o "modo palco"), em ~400 ms | Separar a introdução (rosto) da explicação (quadros). É o momento "agora vou te mostrar" | Dois layers: o vídeo do rosto anima `scale`, `x`, `y`, `border-radius` até o quadrinho, o cartão entra pela esquerda, blur de movimento nos 2–3 quadros do meio |
| 0:21,7–0:31 | "**Neste vídeo**" com sublinhado ciano que **cresce do centro para fora**. Depois três pílulas aparecem na palavra falada: "seus vídeos", "vídeos de clientes", "uma **graninha**" | Tipografia cinética + pílulas sincronizadas | Agenda do vídeo e promessa (inclusive de dinheiro) | Sublinhado com `scaleX 0→1` a partir do centro, ~300 ms. Pílulas em escalonamento sincronizado |
| 0:31,3–0:33 | O conteúdo do cartão some, ~0,5 s de cartão vazio, entram os logos do Claude e depois do Codex (cada um no seu nome falado) | Troca de conteúdo dentro do mesmo cartão | Mostrar as duas opções, uma por vez | Ícone com escala 0,8→1 e leve "pop" |
| 0:33–0:35 | Pílula "o processo é **o mesmo**" | Frase-chave em pílula | Desarmar a objeção "eu uso o outro" | — |
| 0:35,3–0:35,5 | Volta ao rosto com **dissolve com desfoque** (o cartão escurece e borra sobre o rosto) | Transição blur-dissolve | Sair do palco de forma suave | Cruzar opacidade + blur em ~200 ms |
| 0:35,5–0:40,7 | **Checklist de vidro fosco** à esquerda: "Neste vídeo · 1 de 4": Ferramentas grátis, Configurar tudo, Passo a passo, Todos os prompts. Cada item **ganha um check verde na hora em que é falado** e o contador sobe (1 de 4 … 4 de 4) | Glassmorphism (fundo borrado através do cartão) + lista que se completa ao vivo | Dar sensação de progresso e de "pacote completo". O espectador vê o que vai receber | `backdrop-filter: blur(20px)`, borda branca a 15%, check verde com escala; item pendente a 40% de opacidade |
| 0:40,8–0:48 | Transição desfocada para o palco. Uma **caixa de presente** cai de cima (com balanço) e aparece a pílula "Seu presente: **todos os prompts**" + "eu te entrego no final do vídeo ↓" | Ícone com queda e mola + promessa adiada | **Gancho de retenção**: o prêmio fica para o fim | Ícone com `translateY` de −40 a 0 e mola. Texto curto |
| 0:50,2–0:53,3 | No rosto, entra por baixo um **cartão de inscrição** (avatar, "Rob Boliver", "Inscrever-se"). Um cursor clica e o botão vira "Inscrito 🔔" | Simulação de interface | Pedir a inscrição cedo, de forma visual e rápida (3 s) | HTML do botão + cursor animado + troca de estado no clique |
| 0:53,6–0:55,4 | **Cartão de capítulo "01 Como funciona"**: tela azul-escura, arco ciano no canto, primeiro o número "01" numa pílula, depois linhas que formam a caixa, depois o título ("Como" em branco, "funciona" em ciano) com fade + blur. **Whoosh** na entrada | Cartão de capítulo com construção em 3 tempos + som | Virada de seção clara (dá para pular, como num livro) | Sequência: fundo (0), número (100 ms), linhas da caixa (200 ms), título com blur 8→0 (300–500 ms). Whoosh alinhado ao primeiro quadro |
| 0:57,5–1:13 | Palco: ícone de arquivo "meu-video.mp4" + pílula "a gravação crua". Depois "Do jeito manual": **linha do tempo de editor animada**, com forma de onda desenhando-se, cursor andando, trechos vermelhos marcados como "pausa"/"erro", faixas de legenda surgindo e no fim "⏱ um tempão" | Diagrama animado que reencena o problema | Fazer o espectador sentir o trabalho manual (a dor) antes da solução | Onda em SVG desenhada com `stroke-dashoffset`, marcadores vermelhos com pop |
| 1:13–1:21 | Print da página do passo a passo ("Como funciona, em 5 etapas"), com as etapas avançando (1→5) e blocos laranja sendo cortados | Gravação de tela da página de apoio | Mostrar que o material existe e é organizado | Gravação de tela dentro do cartão com cantos arredondados |
| 1:21,8–1:23,6 | Capítulo "**02 As ferramentas**" + whoosh | Mesmo cartão de capítulo | Consistência | Reusar o componente |
| 1:23,6–1:32 | "**o ouvido**" (ícone de orelha) + forma de onda com **cursor de leitura andando** e, embaixo, as palavras "Você / já / deve / …" com o tempo de cada uma | Metáfora visual: ferramenta = parte do corpo | Explicar transcrição para leigos | Onda + playhead + chips de palavra com o tempo |
| 1:32,4–1:42 | Volta ao rosto (com aproximação) e uma **onda de áudio ao vivo** no canto superior esquerdo, reagindo à voz | Medidor de áudio reativo | Manter o conceito "ouvido" na tela enquanto ele fala | Onda calculada do áudio real (FFmpeg `showwaves`) ou amplitude por quadro no HyperFrames |
| 1:42–1:46 | "**a tesoura**": a onda com um trecho vermelho, e uma tesoura separa os dois lados | Metáfora + ação | O corte "acontece" na tela | Trecho vermelho some e os lados se afastam |
| 1:46–1:59 | "**o designer**": cartões entram um por um, cada um na palavra falada: Título (animações), textos, gráficos, outros vídeos | Ícones-miniatura do próprio estilo | Mostrar o que essa ferramenta faz | Grade de 4 com escalonamento sincronizado à fala |
| 1:59,8–2:01,4 | "texto atrás": a palavra **"TEXTO" gigante em ciano, ATRÁS da cabeça** (o gorro cobre parte do X) | Texto atrás da pessoa (recorte do apresentador com máscara) | Demonstrar o efeito no mesmo segundo em que o nomeia. Surpresa visual | Recortar o apresentador (segmentação) e empilhar fundo, texto e pessoa |
| 2:02–2:15 | "**o diretor**": Claude/Codex no topo e as linhas ligando aos 3 (ouvido, tesoura, designer), com **pontos de luz correndo pelas linhas** | Organograma com fluxo animado | Mostrar a hierarquia: a IA coordena as ferramentas | Linhas SVG + ponto viajando pelo caminho |
| 2:15,7–2:17 | Dissolve desfocado para o **cartão vazio, ~1,3 s parado** | — | — | ⚠ Ponto fraco: tela vazia enquanto ele fala |
| 2:17–2:30 | Logos reais: whisper.cpp "ouve e **transcreve**", FFmpeg "corta e **processa**", "animações" (HyperFrames) | Logo + verbo em pílula | Associar o nome difícil a uma função simples | Pílula com 2 palavras, a 2ª em ciano |
| 2:30–2:42 | Prints da página: lista das ferramentas e "Qual plano e qual modelo usar" | Print com destaque | Prova e referência | — |
| 2:42,1–2:43,9 | Capítulo "**03 Instalar uma vez**" + whoosh | Cartão de capítulo | — | — |
| 2:49–2:58 | Logos do Claude e do Codex, o do Claude com **borda ciano de seleção**, e "claude.com/download" | Estado selecionado | "Eu uso este" | Borda + brilho no item escolhido |
| 2:58–3:58 | **Gravação de tela do app**: copiar o prompt, colar, escolher a pasta, aprovar a instalação. Lower third "NA MINHA COMUNIDADE · O material completo **está lá**" | Gravação de tela no cartão + PiP + chamada para a comunidade | Mostrar que é fácil e real | Gravação de tela em cartão arredondado, PiP à direita |
| 3:58–3:59,3 | Capítulo "**04 O primeiro vídeo**" + whoosh | — | — | — |
| 4:03–4:28 | Finder com as pastas criadas, arrastar o vídeo para o chat | Gravação de tela | — | — |
| 4:31–4:41 | "você falando" e "videoaula" → seta → "meu-estilo.md" | Diagrama de entrada → saída | Explicar o arquivo de estilo | — |
| 4:42–4:44 | Print do **Prompt 2** completo | Print | Prova | — |
| 4:44–4:55 | Rosto + **checklist de vidro "Prompt 2 · 2 de 4"**: Analisar o vídeo ✔, Achar os erros ✔, Sugerir os cortes (girando), Preparar a 1ª versão (apagado) | Mesmo componente de checklist, agora com **estado "carregando"** | Simular a IA trabalhando, em sincronia com a fala | Item atual com spinner, os seguintes a 40% |
| 4:55–5:45 | Gravação de tela: a lista de cortes, "Posso cortar?", "ok", escolha do modelo, a tela do Codex (tema escuro), pedido de ajuste "entre 00:12 e 00:16 mantém a pausa" | Gravação de tela com **zoom em detalhes** | Mostrar o diálogo real com a IA | Zoom suave na região do clique |
| 5:45,9–6:01 | "**Peça mais**": 3 cartões entram na fala: legenda só no começo, legenda no vídeo inteiro, corte para Reels (vertical) + "abre o projeto de novo" | Grade de opções | Mostrar as possibilidades | — |
| 6:01–6:19 | Gravação de tela: subir vídeo e screenshots de referência e pedir "faz igual" | — | — | — |
| 6:19,4–6:21,2 | Capítulo "**05 Seu estilo vira skill**" + whoosh | — | — | — |
| 6:21–7:00 | Gravação de tela: "Transforma o meu estilo numa skill", o Finder com os arquivos e a nota "usados de novo no próximo vídeo" | — | Reaproveitamento = menos tokens | — |
| 7:00–7:19 | "vídeo com avatar → Claude" e depois "**HeyGen** → vídeo com avatar → **edição** → Claude", com lower third "LINK NA DESCRIÇÃO · HeyGen · avatar digital" | Fluxo que vai ganhando etapas | Encaixar o patrocínio ou afiliado no assunto | Blocos e setas entrando em sequência |
| 7:19–7:28 | Rosto, "E é isso". Lower third "LINK NA DESCRIÇÃO · **Tudo o que eu mostrei está lá**" | — | Entregar o presente prometido aos 0:40 (fecha o gancho) | — |
| 7:28–7:39 | Prints do site do passo a passo e dos "Links oficiais" | Prova | Cumprir a promessa | — |
| 7:39,7–7:46 | Rosto. Lower third "COMENTA AQUI EMBAIXO · Quero saber **a sua opinião**" (a caixa entra vazia e o texto aparece depois) | Chamada para comentar | Engajamento | O mesmo componente de lower third |
| 7:46–8:03 | Rosto. Recomendação final, e o cartão de inscrição volta com o cursor clicando "Inscrito". Termina em "Tchau, tchau" e aceno | Fechamento simples | Fim rápido, sem tela final longa | — |

---

## 3. Desconstrução das técnicas

### 3.1 Cortes e ritmo
- **Corte de pausa agressivo.** Sobram só 50–100 ms entre as frases, com 24 emendas por minuto. O resultado é ~201 palavras por minuto: o vídeo parece "rápido" sem acelerar a voz.
- **Punch-in alternado** nas emendas do rosto: aberto ↔ fechado (~1,0 ↔ ~1,2) e enquadramento deslocado para os lados. Sem isso, cada corte de pausa seria um "pulo" incômodo.
- **Regra de troca de modo:** rosto em tela cheia quando ele **opina, promete ou pede algo**. Palco com quadros quando ele **explica**. Gravação de tela quando ele **demonstra**. A edição decide o modo pela função da frase, não pelo relógio.
- **Cortes motivados pela fala.** As trocas caem no início de frases-chave ("Então no vídeo de hoje…", "Bom, antes de começar…") e os capítulos dividem o vídeo em 5 blocos de 1 a 2,5 minutos.

### 3.2 Motion design
- **Construção em camadas:** caixa → texto. Os componentes (lower third, capítulo, pílula) nunca aparecem prontos. Primeiro surge o recipiente, depois o conteúdo, a 100–250 ms de distância.
- **Tudo é sincronizado com a palavra.** Pílulas, ícones, checks e cartões entram no instante em que a palavra é falada (dá para fazer com o tempo de cada palavra do whisper).
- **Movimento curto e com mola.** As entradas duram 200–400 ms. Não vi nada que dure mais de ~0,5 s.
- **Desfoque como transição.** Saídas e trocas usam blur + opacidade, nunca wipe chamativo nem efeitos de pacote pronto.
- **Metáforas consistentes:** ouvido, tesoura, designer, diretor. Cada ferramenta vira um papel humano, com ícone fixo.
- **Profundidade:** cartões em perspectiva 3D em volta da cabeça na abertura, texto atrás da pessoa e vidro fosco sobre o vídeo. É profundidade real (camadas), não decoração.
- **Interface simulada:** botão de inscrição com cursor, checklist com spinner, ponto de luz correndo no organograma. A edição "parece software", o que combina com o tema.

### 3.3 Tratamento visual
- **Duas temperaturas de tela:** o rosto é escuro e dessaturado (brilho 62/255, saturação 8), com acentos verdes e azuis do cenário. O palco é claro (#F1F5F9 com grade) com cartões escuros. O contraste claro × escuro avisa o modo sem precisar de texto.
- **Paleta curta:** azul-marinho quase preto (#020104 a #0B222F, com brilho ciano nos cantos), **ciano de destaque #00C1EC**, branco, verde (só nos checks), vermelho (só em erro ou corte) e laranja (só no logo do Claude). As cores têm função.
- **Tipografia:** uma família sem serifa geométrica em negrito (parecida com Inter ou SF Pro, mas não confirmei qual), com destaque em ciano em **1–2 palavras por frase** ("Edite vídeos com **IA**", "Como **funciona**", "uma **graninha**").
- **Layout do palco (em 1280×720):** cartão principal em x 26–998, y 86–633 (76% da largura), cantos ~16 px, sombra suave. Quadrinho do apresentador em 9:16 (~217×360) à direita, centralizado na vertical. Margem de ~26 px.

### 3.4 O que é narrativa e o que é decoração
- **Reforça a narrativa:** checklist de agenda, presente prometido, capítulos, ouvido/tesoura/designer/diretor, linha do tempo "do jeito manual", texto atrás da cabeça (demonstra o que diz), gravações de tela.
- **Mais decorativo:** os cartões flutuantes da abertura (funcionam como vitrine, mas o conteúdo é ilegível), o arco ciano dos capítulos, os brilhos de canto. São baratos e consistentes, então não atrapalham.

---

## 4. Narrativa, falas e retenção

**Estrutura:** gancho (0:00–0:21) → promessa e agenda (0:21–0:48) → pedido de inscrição (0:50) → 5 capítulos → entrega do presente (7:20) → comentário e despedida (7:39–8:03).

**Mecanismos de retenção:**
1. **Gancho em 3 frases:** reconhecimento ("Você já deve ter visto…"), benefício ("ganhe muito tempo") e lacuna ("poucos te mostram como"). Os dois primeiros têm prova visual na tela.
2. **Agenda visível** (o checklist "1 de 4"): o espectador sabe quanto falta.
3. **Recompensa adiada:** "Seu presente: todos os prompts — no final do vídeo". Ela é entregue de fato (7:20–7:39), sem trair a confiança.
4. **Mudança de estímulo a cada 2–6 s:** troca de modo, aproximação, pílula, ícone ou gravação.
5. **Capítulos** cortam o vídeo em blocos curtos, cada um com uma pequena promessa ("Instalar uma vez").
6. **Linguagem de conversa:** "bora lá", "acredita em mim", "calma que você não vai precisar…", com objeções respondidas no momento certo ("tanto faz", "grátis", "não precisa instalar à mão").
7. **Fim curto:** nada de tela final de 20 s. Ele pede comentário, recomenda e se despede.

**Onde a edição poderia melhorar (sem mexer no conteúdo):**
- **2:15,8–2:17:** cartão vazio parado por ~1,3 s enquanto ele fala. Isso deveria ser preenchido ou cortado mais cedo.
- **2:58–3:58:** um minuto quase todo de gravação de tela com texto pequeno e sem zoom. Pede zoom no campo onde ele clica e destaques do que importa.
- Parte do texto dos prints (1:13, 2:30, 7:28) é **ilegível**, mesmo em tela cheia. Era melhor ampliar o trecho citado.
- A **transcrição automática erra os nomes** ("Cloud" por Claude, "FF-MPEG", "prontos" por prompts). Como o vídeo não tem legenda corrida, isso não aparece, mas nos nossos cortes com legenda é um risco.
- O áudio fica em **−19,6 LUFS**, baixo para celular. Eu entregaria em −14.

---

## 5. Som

- **Voz:** única fonte, muito comprimida (variação de volume de só 2 LU). Os cortes de pausa deixam silêncio digital entre as frases, sem ruído de sala e **sem trilha**. Isso aproxima a voz ("ele está falando comigo") e deixa as palavras nítidas.
- **Efeitos:** whoosh curto (~0,3–0,5 s, ruído de banda larga) na entrada de cada cartão de capítulo (0:53,6, 1:21,8, 2:42,1, 3:58, 6:19,4). Não achei impactos, risers nem cliques nas pílulas. É possível que haja efeitos muito baixos que o espectrograma não separa da voz.
- **Silêncio estratégico:** não há. O vídeo nunca "respira", e esse é o estilo dele. Nos nossos cortes curtos isso funciona. Em conteúdo reflexivo (mentalidade, finanças), uma pausa de 300–500 ms antes da frase-chave pode valer mais.

---

## 6. O que dá para reproduzir com o que temos

| Técnica | Ferramenta | Confiança |
|---|---|---|
| Corte de pausa com sobra de 50–100 ms | whisper.cpp (tempos das palavras) + FFmpeg | Alta |
| Punch-in alternado nas emendas | HyperFrames ou FFmpeg (`crop`/`scale`) | Alta |
| Pílulas, lower thirds, capítulos, checklist, sublinhado, ícones com mola | HyperFrames (HTML + animação) | Alta |
| Vidro fosco sobre o vídeo | HyperFrames (`backdrop-filter`) | Alta (testar na renderização) |
| Palco claro com cartão e quadrinho 9:16 do apresentador | HyperFrames | Alta |
| Onda de áudio reativa | FFmpeg `showwaves` / amplitude por quadro | Alta |
| Whoosh nos capítulos | Precisa de uma biblioteca de efeitos (gratuita/licenciada) ou síntese em código | Média: **ainda não temos sons** |
| Texto atrás da pessoa | Precisa recortar o apresentador (segmentação: MediaPipe/rembg ou o `media-use` do HyperFrames) | Média: **requer instalar e testar** |
| Cartões em perspectiva 3D em volta da cabeça | HyperFrames (CSS 3D) | Alta |
| Loudness em −14 LUFS | FFmpeg `loudnorm` | Alta |
