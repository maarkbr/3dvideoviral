# REF-005 — Análise técnica

Dois vídeos de terceiros enviados pelo dono (estudo de **técnica**, nunca de identidade):
- **A**: anúncio de agência de marketing digital em **tipografia cinética** exibida numa tela de aparelho inclinada em 3D (mockup) num quarto escuro com luz de persiana.
- **B**: peça de **motion design de interface** (widgets em grade "bento") com a câmera viajando entre os cartões; sem fala.

Originais em `C:\Users\isaac\Downloads\referencias\` (não mexidos). Cópia de trabalho: `C:\Cortes\referencias\ref005\` (`A.mp4`, `B.mp4`, `analise\`).

## 1. Ficha técnica (medido)
| | A | B |
|---|---|---|
| Resolução / fps | 576×1024 / 30 | 576×1024 / 30 |
| Duração | 45,77 s (1.373 quadros) | 16,83 s (505 quadros) |
| Codecs | H.264 + AAC 44,1 kHz | H.264 + AAC 44,1 kHz |
| Loudness | −13,6 LUFS, LRA 1,7, pico +0,8 dBFS (estoura) | −17,0 LUFS, LRA 7,5, pico +0,4 dBFS (estoura) |
| Fala | locução contínua, 123 palavras, 164 pal/min | **nenhuma** (o whisper alucinou "Transcrição e Legendas por…", texto típico dele em trechos só de música) |
| Trocas de cena (limiar 0,25) | 1,43 · 10,37 · 15,33 · 32,40 · 39,10 s | 15,60 s (corte para o logo) |
| Voz × pausas | 15,4 dB (trilha baixa por baixo) | — |

## 2. Método e cobertura (honestidade)
| O quê | Como | Cobertura |
|---|---|---|
| Mapa | 2 quadros/s, folhas com tempo carimbado | 100% dos dois vídeos |
| Movimento por segundo | Diferença média entre quadros (OpenCV) | 100% |
| Quadro a quadro | **Todos os quadros** (30/s) | A: 0–3 s, últimos 3 s, 1,2–1,8, 4,6–5,4, 10,2–10,8, 14,9–15,6, 24,8–25,4, 38,8–39,5 s · B: 0–3 s, últimos 3 s, 0–1,0, 5,8–6,5, 8,8–9,4, 12,7–13,4, 15,2–15,7 s. **Vi de fato** as folhas de A 0–0,8, 10,2–10,8, 14,9–15,6 e B 0–1,0; as demais foram geradas e estão em `analise\*\med\`, mas não as examinei uma a uma |
| Câmera | Correlação de fase entre quadros vizinhos (deslocamento global em px/quadro) | 100% |
| Curvas | Largura do bloco por componente conectado (B, quadros 0–20); velocidade da câmera (B, 6,9–8,0 s) | 2 curvas medidas; as demais são **estimadas** visualmente |
| Cor | k-means com 6 cores no quadro central de cada cena + luminância/saturação (HSV) + contraste WCAG entre a cor mais clara e a mais escura | 6 cenas (A) + 5 (B) |
| Som | Ataques por spectral flux (limiar mediana + 2,5 desvios) e RMS | 100% (80 ataques em A, 25 em B) |
| Fala | whisper large-v3-turbo, só como régua de tempo | 100% |

**Medido** = tem número desta tabela. **Observado** = visto nas folhas. **Hipótese** = marcado assim no texto. Não identifiquei programa de edição nem fontes com certeza.

## 3. Linha do tempo — Vídeo A (cenas)
| Tempo | Cena | Fundo da "tela" | Intervenção (resumo) | Nível |
|---|---|---|---|---|
| 0,00–1,43 | Abertura | creme | "Sua / **empresa** / até vende" entram palavra a palavra; estrelas desfocadas rosas nos cantos ganham opacidade; pílula "$$$" | N2 |
| 1,43–10,37 | Problema | carvão | "Mas o **Digital** ainda não virou" → "Uma **Máquina** / Previsível de **Crescimento**" com **linha de gráfico neon que cresce** e marcadores $10M/$30M/$50M → "Enquanto isso" (estrela grande gira) → grade de bonecos com **1 vermelho** → "+Leads" com **ondas concêntricas** → "dominam a **atenção**" | N3 |
| 10,37–15,33 | Virada | creme (entra com **flash de luz branca**) | "O problema / **Não é**" + ícone de celular com X → "Falta de **PRODUTO**" com cartão de produto → **tarjas** "Posicionamento / Estratégia / Execução" empilhando | N3 |
| 15,33–32,40 | Prova | preto | **Contador de anos rolando** (2015 → 2026) com etiqueta "R$50Mi" → "Marketing **Digital**" com seta desenhada → **ícones de setor** (indústrias, incorporadoras, distribuidores, lojistas) em círculo vermelho que encolhe → **órbita** de ícones de serviço em volta do gráfico | N3–N4 |
| 32,40–39,10 | Promessa | creme | "Tudo pensado para **transformar**" + gráfico de barras desfocado → "Atenção → **Faturamento**" (barra que enche) → "Porque empresa **séria**" → "Não precisa de **Marketing** bonito" (palavra **circulada** à mão) | N2–N3 |
| 39,10–45,77 | Fecho | carvão | "Precisa de marketing que **vende!**" (palavra sublinhada) → logo da agência segura ~4,6 s; preto no último quadro | N2 |

## 4. Linha do tempo — Vídeo B
| Tempo | O que acontece (observado + movimento medido) | Nível |
|---|---|---|
| 0,00–0,60 | Fundo cinza claro com vinheta. Blocos (brancos e pretos, cantos arredondados) **nascem de pontos e crescem** até formar a grade (bloco principal: 50 → 280 px em 333 ms) | N3 |
| 0,60–5,90 | A câmera entra na grade (zoom + pan em diagonal); os blocos viram **widgets**: calendário "Daily Activity" com dias que acendem em verde-limão, bateria 8% → 40% → 57% com barras laranja, relógio analógico com ponteiro girando | N3 |
| 5,90–9,00 | Card de carro: "Mercedes-Benz 0% → 22% → 100%" com barra verde que enche e o carro entrando em cena | N3 |
| 9,00–12,90 | Mapa com rota que se desenha e seta de navegação; chamada "Mom" com botão vermelho; card "Next Flight" | N3 |
| 12,90–15,40 | A câmera **recua e revela a grade inteira** (todos os widgets juntos), segura ~1 s quase parada (0,7 px/quadro) | N4 |
| 15,40–16,83 | **Corte seco** para preto com o monograma dos autores | N2 |

## 5. Autoavaliação da análise (1 a 10)
| Quesito | Nota | Justificativa |
|---|---|---|
| Precisão temporal | 8 | Cenas, ataques de som e palavras medidos; sincronia texto × fala medida em 5 pontos, não em todos |
| Observação dos quadros | 6 | Folhas completas a 2 q/s nos dois vídeos; quadro a quadro de verdade só em 4 trechos (os outros foram gerados, não examinados) |
| Profundidade de cor | 7 | k-means e contraste por cena; não medi o contraste de cada texto contra o seu fundo local |
| Profundidade de motion | 6 | 2 curvas medidas e o mapa de câmera; as entradas de texto do A são estimadas pela aparência |
| Mapa fala → visual | 7 | Cobre o vídeo A inteiro por cena; não palavra por palavra |
| Composição | 7 | Hierarquia e camadas descritas; sem medidas de margem em px |
| Legenda e tipografia | 6 | Fontes são hipótese; tamanhos estimados em % da altura |
| Viabilidade de implementação | 8 | Receitas e código-base para as 6 técnicas mais úteis no nosso HyperFrames |
| Clareza | 8 | Tabelas por arquivo, medido × observado separados |

**Ficou de fora:** análise palavra a palavra do A, rastreio de cada texto, identificação da música, contraste local de cada legenda. Motivo: economia de tokens pedida no manual (§4) e no pedido ("seja rápido").
