# REF-002 — Análise forense

**Vídeo:** "Como fazer Motion Graphics INSANOS com Opus 5.5", de Felipe Borges (canal Fala IA!)
**Arquivo recebido:** 1920×1080, 23,976 fps, H.264 + AAC 44,1 kHz estéreo, 24:34 (1.473,7 s), 149 MB (via Google Drive)
**Formato:** aula longa 16:9. **Abertura editada com muito motion design (0:00–1:48)**, depois gravação de tela com o apresentador num quadrinho (PiP)
**Data da análise:** 28/11/2026

> Vídeo de terceiros, usado só como estudo. No repositório fica só a transcrição (texto) e as medidas.

---

## 0. Como analisei e qual é a confiança

| O quê | Como | Cobertura |
|---|---|---|
| Visão geral | 1 quadro a cada 3 s, em folhas com o tempo carimbado | 100% (492 quadros) |
| Abertura editada | Quadro a quadro a 2,5 quadros/s | **0:00–1:48 inteira**, trecho a trecho (8 folhas de 20 quadros) |
| Animações de exemplo | 1 quadro/s | App de entrega (7:54), showreel "Claude" (8:45), Steve Jobs (20:40) |
| Cortes | Detector de mudança de cena do FFmpeg | 131 trocas de cena |
| Fala | whisper.cpp large-v3-turbo, com tempos | 100% (4.915 palavras) |
| Volume e pausas | EBU R128 + detector de silêncio a −60 dB | 100% (pausas: amostra de 3 janelas de 100 s) |
| Som | Espectrograma da abertura e de um trecho do meio | Amostragem |

**Limites honestos:**
- Não vi os ~35.300 quadros um por um. Vi 1 a cada 3 s no vídeo todo e 2,5 por segundo na abertura, que é onde está quase toda a edição.
- Eu não ouço o áudio. Sei **onde** há trilha (pelo desenho do som), mas não o estilo da música.
- Curvas de animação, fontes e programa de edição são **hipóteses** pela aparência.
- Muitas animações no vídeo **não são edição do Felipe**: são vídeos de outras pessoas mostrados em tela (posts do X). Separei o que é edição dele do que é conteúdo exibido.

---

## 1. Números-chave

| Medida | Valor | O que significa |
|---|---|---|
| Velocidade da fala | **~200 palavras/min** | Igual à REF-001: pausas cortadas |
| Loudness | **−16,5 LUFS**, LRA 5,1 LU, pico −3,4 dBFS | Mais alto que a REF-001 (−19,6), mas ainda abaixo de −14 |
| Trilha | **Só na abertura (0:00–1:48)**, contínua por baixo da voz | Na abertura há só 1 silêncio em 100 s. No resto, 31 a 35 pausas a cada 100 s, sem trilha |
| Trocas de cena | 131 no total (mediana de 2,4 s entre elas) | Concentradas na abertura e nas demonstrações |
| Densidade de edição | **Abertura: algo muda a cada 0,5–1,5 s.** Corpo: planos de **até 90 s** sem nada mudar | Duas metades com ritmos opostos |

---

## 2. A abertura (0:00–1:48) quadro a quadro

É a parte que mais nos interessa: 108 s com o nível de motion design que queremos nos cortes.

| Tempo | O que acontece | Técnica | Objetivo | Como reproduzir |
|---|---|---|---|---|
| 0:00–0:05 | Rosto em tela cheia: "Desde que o Opus 5.5 foi lançado, as pessoas têm gerado vídeos insanos" | Abertura a frio, cenário com néon roxo/azul e luz quente | Afirmação grande logo de cara | — |
| 0:05 | Corte seco para o post do X com o vídeo de exemplo tocando. O rosto vira um **quadrinho com cantos arredondados no canto inferior esquerdo** | B-roll de prova + PiP | Mostrar o que ele diz no mesmo segundo ("esse daqui que você tá vendo") | Gravação de tela em tela cheia + vídeo do rosto em quadrinho |
| 0:05–0:49 | Sequência de exemplos (avatar, Drill, tempestade, espiral, pássaros, buraco negro, foguete), cada um **2–6 s** | Montagem de provas | Encher o olho antes de qualquer explicação | Trechos curtos, cortes secos |
| 0:49,5 | **Mudança de layout:** o rosto vira um **cartão vertical à esquerda** (cantos arredondados, borda roxa) e à direita entra um **fundo claro com manchas de cor desfocadas** (azul e pêssego) | "Modo palco" claro | Avisar que agora começa a explicação | Igual ao palco da REF-001, só que com o rosto à esquerda e o gradiente em manchas |
| 0:50–0:53 | Post com o prisma (Pink Floyd) e então um **mural de posts em colunas rolando**, com desfoque de profundidade e uma barra de dias "seg ter qua… dom" em que a **pílula ativa desliza** de dom para qua | Mural em rolagem + seletor animado | "vídeos que a gente vê **quase todos os dias**": a barra de dias é a frase | Grid em colunas com `translateY` contínuo + pílula com `left` animado |
| 0:54–0:56 | O mural escurece e desfoca, e **um post sai à frente** (escala ~1,1, sombra), trocando de vídeo a cada ~0,6 s | Focus pull (foco seletivo) | "vem sempre uma frase…": escolher um exemplo entre muitos | Camada de trás com `blur` + `opacity 0.4`; card da frente com escala e sombra |
| 0:57–0:59 | Post "Fiz isso **com um único prompt**": as palavras ganham **marca-texto amarelo** na hora em que ele as fala | Marca-texto sincronizado | Apontar a frase exata que ele vai contestar | Faixa amarela com `scaleX 0→1` da esquerda, ~250 ms, no tempo da palavra |
| 0:59–1:00 | Post "em **15 minutos**" com marca-texto e um **relógio circular contando 04:39 → 15:00** que salta do canto | Contador + anel de progresso | Dar peso visual ao número | Anel SVG com `stroke-dashoffset` + número contando |
| 1:00,5–1:02,5 | Post "em **3 linhas**": a imagem do vídeo entra com **falha digital (glitch RGB)** e o logo "CLAUDE" em vermelho se monta | Transição glitch, usada **uma vez** | Ritmo de "e mais um… e mais um…" | Deslocar canais R/G/B 2–3 quadros |
| 1:03–1:04,5 | Fundo limpo. **"Mas a realidade…"** surge palavra por palavra, com reticências que se desenham | Tipografia cinética | **Virada do argumento** com respiro visual (tela vazia de propósito) | Cada palavra: opacidade + `translateY 8→0`, 120 ms entre elas |
| 1:04,5–1:08,5 | Dois cartões lado a lado: **"o que você vê"** (o vídeo bom) × **"o que você consegue"** (um vídeo genérico "VÍDEO ÉPICO" com gradiente) | Comparação lado a lado com legenda em pílula | Mostrar a expectativa contra a realidade | Dois cartões + rótulo com ponto colorido |
| 1:09–1:10 | Um **X vermelho** carimba o cartão genérico, que treme | Carimbo de erro | Julgamento visual | Ícone com escala 1,4→1 + tremor de 3 quadros |
| 1:10,5–1:12,5 | O cartão genérico se **multiplica numa grade 3×3** de cópias idênticas, que depois desbotam | Repetição = "genérico" | Traduzir "cara de vídeo totalmente genérico" em imagem | Clonar o card com escalonamento de 40 ms |
| 1:13 | **"AI slop"** gigante, preto, sobre a grade desbotada | Palavra-título | Nomear o problema | Texto 3× maior, entrada com escala |
| 1:13,4 | **Troca de cor do fundo para azul-marinho escuro** (gradiente azul) | Mudança de "capítulo" por cor | Separar problema de causa | Fundo animado em ~300 ms |
| 1:13,8–1:15 | "Isso acontece porque…" (rótulo pequeno) + post do Thariq com marca-texto em "10 mil caracteres" | Prova + destaque | — | — |
| 1:15,8–1:17 | **Gráfico waffle 10×10**: pílula "o prompt", o número sobe 8%→**10%** e 10 quadradinhos acendem em azul | Visualização de dados | Tornar "10% do resultado" visível | Grid 10×10, células acendem em ordem com 15 ms entre cada uma |
| 1:17,8–1:18,6 | Pílula laranja "a execução": o número **conta 0→68%→90%** e as células enchem de **laranja** em onda | Contador + preenchimento | O contraste 10 × 90 em cor | Mesmo grid, cor nova, contagem de ~700 ms |
| 1:19–1:20,5 | "é a forma como você **executa**": a palavra final ganha **marca-texto laranja** | Marca-texto | Fixar a palavra-chave | — |
| 1:20,6–1:22,5 | Volta ao fundo claro. **"Nessa aula, vamos entender:"** palavra por palavra, grande, e depois **encolhe e sobe** para virar cabeçalho | Título que vira cabeçalho | Transição para a agenda sem corte | Escalar de 1 para 0,35 e mover para o topo em ~400 ms |
| 1:22,5–1:33 | **Agenda 01, 02, 03:** cada item tem número em círculo azul, texto que **muda de cinza para preto palavra por palavra enquanto ele fala** (efeito karaokê) e uma **mini-interface animada** à direita (cartão de vídeo com "1,1 mi", campo "um único prompt" com cursor e "?", controle deslizante de "slop" para "nível" andando) | Lista sincronizada + ícone de interface | Agenda com promessa clara, sem nenhuma palavra solta | Cada palavra tem o seu tempo (whisper). Cor `#BBB → #111` no instante da palavra |
| 1:33,8–1:35 | "No final dessa aula" + **barra de progresso 2%→88%→100%** (azul, que vira laranja no 100%) | Barra de progresso | "Você vai sair daqui pronto" | Contador + barra, troca de cor no fim |
| 1:36–1:38 | Grade 3×2 de miniaturas de animações, trocando sozinhas, e **"impossível"** surge grande | Vitrine | — | — |
| 1:38,5–1:39,5 | O "im" de "impossível" é **riscado em vermelho e cai** (com gravidade e giro), sobrando **"possível"** | Piada cinética com a palavra | O momento de virada emocional da promessa | Traço vermelho que cresce + "im" com `translateY` e `rotate` acelerando para baixo |
| 1:40–1:41 | "Usando apenas **o • Opus 5.5**" (o nome numa pílula com ponto azul) | Pílula de produto | — | — |
| 1:42–1:44,5 | Pílulas "extensões" e "ferramentas externas" aparecem, são **riscadas e caem** girando para fora da tela | Mesmo truque de queda, repetido para fechar a ideia | "sem nenhuma extensão, sem nenhuma ferramenta" | Reaproveitar a animação de queda |
| 1:45–1:47 | "Opus 5.5" **se transforma** em "Se isso te interessa," (as letras se misturam) + **ícone de xícara de café** | Transformação de texto + ícone literal | "pega o seu café": o ícone é a fala | Morph de texto (troca com desfoque) + ícone com mola |

---

## 3. O corpo da aula (1:48–24:34)

| Tempo | O que acontece | Leitura de editor |
|---|---|---|
| 1:48–3:18 | Diagrama "Seu brief → Opus 5.5 → 4 caminhos → MP4" (fundo bege, cartão laranja). **O mesmo quadro por ~90 s**, só com o cursor apontando | ⚠ Ponto mais fraco: o diagrama deveria se montar por partes e destacar o caminho falado |
| 3:20–4:30 | Posts do X (curso de motion design, explicação do Tommy de Rossi) com marca-texto azul na frase lida | Funciona: ele lê, o destaque segue a leitura |
| 4:33–4:50 | Volta ao diagrama, agora **ampliado** no caminho 1 | Bom uso do zoom para dizer "este aqui" |
| 4:51–5:40 | Prompt e **resultado do app de entrega** em tela cheia, comparado com a versão feita com HyperFrames | Demonstração antes/depois |
| 5:51–7:45 | Texto do prompt e do CLAUDE.md, com rolagem e **marca-texto azul por linha** enquanto ele lê | Longo, texto pequeno demais para celular |
| 7:54–8:14 | Resultado "rango" (app de entrega) em tela cheia, rosto no canto superior direito | — |
| 8:45–9:35 | Showreel "Claude motion designer" (squash & stretch, keyframes, curvas, partículas, "755 quadros") | Ótima referência de motion puro (é o resultado da IA, não edição) |
| 9:36–10:58 | Prompt com referência + vídeo do Notion gerado | — |
| **11:00–12:27** | **Merchan da comunidade (AIVerso):** rosto em tela cheia com **QR code fixo** no canto inferior direito, depois rolagem do site | Patrocínio no meio, sinalizado pelo QR. O QR volta no fim |
| 12:30–14:20 | Prompt do Notion + vídeo final ("Mil", "Nenhuma resposta.", "Notion") | — |
| 14:24–15:30 | Site com a galeria de vídeos feitos com Opus 5.5 | "O ouro escondido", promessa feita aos 9:43 e cumprida aqui |
| 16:12–19:35 | Prompt completo e tabela de "batidas": **três minutos de texto rolando**, quase sem ajuda visual | ⚠ Segundo ponto fraco |
| 19:39–20:25 | Vídeo final do Notion com som sincronizado | — |
| 20:27–21:20 | História do Steve Jobs (animação de terceiros) e colagem animada | Exemplo de **som sincronizado a cada evento** |
| 21:24–23:28 | Videoclipe de 12 h do Donald (estilo anime) | "Até onde dá para chegar" |
| 23:29–24:34 | Rosto em tela cheia, QR code de volta. Aos 24:18, **cartão de inscrição com cursor clicando** no canto inferior esquerdo. "Falou!" | Fechamento curto |

---

## 4. Desconstrução

### 4.1 Edição e ritmo
- **Duas velocidades no mesmo vídeo:** abertura com algo mudando a cada 0,5–1,5 s, corpo com planos de até 90 s. A abertura é um "trailer" que compra a atenção, e o corpo vive da curiosidade pela demonstração.
- **Corte de pausa** dá ~200 palavras/min, mas no corpo ficam pausas naturais (31–35 a cada 100 s). Ele não força o ritmo onde a tela precisa de tempo para ser lida.
- **Corte seco** domina. Transição chamativa só uma vez (o glitch em 1:00).

### 4.2 Motion design (abertura)
- **Cada frase vira uma imagem própria.** "Todos os dias" vira a barra de dias, "único prompt" o marca-texto, "15 minutos" o relógio, "genérico" a grade de clones, "10% / 90%" o waffle, "impossível → possível" a palavra riscada, "pega o seu café" a xícara.
- **Truques de palavra (kinetic gags):** riscar e derrubar ("im", "extensões", "ferramentas externas"), transformar uma palavra em outra, título que encolhe e vira cabeçalho.
- **Karaokê de leitura:** o texto da agenda passa de cinza para preto **no ritmo da fala**. É a ponte entre legenda e motion design, e é muito útil para cortes verticais.
- **Dados como protagonistas:** waffle 10×10, contador, anel e barra de progresso. Números nunca aparecem "parados".
- **Profundidade por foco:** mural desfocado atrás e um cartão nítido à frente.
- **Cor muda com o argumento:** claro para a promessa, **azul-marinho para a causa** (10/90), claro de novo para a agenda.

### 4.3 Visual
- Palco claro (#F4F4F6 com manchas azul e pêssego desfocadas), tipografia sem serifa preta e pesada (estilo Inter/SF Display), azul royal (#2F5BFF aprox.) para pílulas e números, **laranja (#FFA51F aprox.)** para o contraste e o "100%".
- O rosto é sempre um **cartão vertical arredondado** (esquerda na abertura, canto no corpo) com borda roxa fina que conversa com a luz do cenário.
- Câmera: cenário escuro com néon roxo e azul, luz quente prática (abajur), "ON AIR" e quadro de macaco. Identidade forte e consistente.

### 4.4 Som
- **Trilha só na abertura**, contínua por baixo da voz, e corta quando começa a aula (1:48). Assim a trilha marca "isto é a vitrine" e o silêncio marca "agora é aula".
- Não identifiquei efeitos sonoros próprios da edição dele (whoosh, pop). As animações de exemplo trazem o próprio áudio.
- −16,5 LUFS: ainda baixo para celular. Eu entregaria em −14.

### 4.5 Retenção e narrativa
1. **Prova antes da promessa:** 50 s de exemplos impressionantes antes de dizer do que é a aula.
2. **Inimigo comum:** "Eu fiz isso com um único prompt" (a frase que irrita). Ele cria um antagonista e se coloca do lado do espectador.
3. **Virada com dado:** "o prompt é 10%, a execução é 90%". Uma tese memorável, mostrada em gráfico.
4. **Agenda de 3 itens** + barra "no final dessa aula 100%".
5. **Promessas adiadas e cumpridas:** "o ouro escondido" (prometido aos 9:43, entregue aos 14:34) e "até onde o Opus pode chegar" (guardado para o fim).
6. **Escalada:** prompt cru → com regras (CLAUDE.md) → com referência → com prompt completo → videoclipe de 12 h. Cada exemplo é melhor que o anterior.
7. **Merchan no meio** (11:00), depois de entregar valor, e não no começo.

### 4.6 O que é opinião dele (não fato)
- "Pure HTML é melhor que Remotion/HyperFrames no Opus 5.5": ele baseia isso no post de uma pessoa e em **uma** comparação com **outro modelo** (GPT) usando HyperFrames. Não é um teste controlado. Vale como hipótese, não como regra. Vou testar no nosso fluxo antes de mudar qualquer coisa.

---

## 5. Lições de processo (o conteúdo da aula vale para nós)

A aula ensina um método de produção que se aplica diretamente ao nosso trabalho:

1. **Referência antes de tudo.** Sem referência, sai "cara de IA" (cores padrão, movimentos genéricos).
2. **Laço de autocrítica antes de mostrar:** renderizar quadros, dar nota de 1 a 10 por critério, consertar os 3 piores problemas e repetir até tudo passar de 8. Só depois renderizar o vídeo inteiro.
3. **Tabela de batidas antes do código:** cada momento do vídeo numa tabela (tempo, o que aparece, o que se ouve) para aprovar **antes** de renderizar. Mudar uma linha é barato, renderizar de novo é caro.
4. **Memória da marca em arquivo:** depois de um trabalho aprovado, salvar logo, fontes, cores e componentes num `.md`, para o próximo sair igual.
5. **Som sincronizado com cada movimento** é o que separa o "bom" do "profissional" (Steve Jobs, showreel do Claude).
6. **Dados reais da marca:** visitar o site, capturar telas reais, usar o logo e as cores reais.
