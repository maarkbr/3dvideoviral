# REF-005 — Motion design

Tempos em segundos do vídeo, quadros a 30 fps (1 quadro = 33 ms). **M** = medido, **O** = observado nas folhas, **H** = hipótese.

## 1. Câmera
| Vídeo | Medida | Leitura |
|---|---|---|
| A | Deslocamento global 0,1–0,8 px/quadro em quase todo o vídeo (M); picos só nos cortes | Câmera "na mão" simulada: o aparelho inclinado (≈ 8–10° em Y e leve perspectiva, O) **respira** sem nunca parar. Dá vida a um vídeo que, no fundo, é texto sobre fundo liso |
| B | 5–12 px/quadro o tempo todo, com direção que muda a cada 1–2 s (M); para em 14 s (0,7 px/quadro) antes do corte | Câmera viajando sobre um plano 3D inclinado: cada viagem leva o olho ao próximo widget, que acabou de "acordar" |

**Curva medida da câmera (B, viagem 6,9–8,0 s):** velocidade |dx| por quadro = 2 2 2 2 3 3 4 4 6 7 8 9 10 12 13 15 16 17 19 19 19 19 19 18 17 16 15 13 12 12 11 10 9 8 → aceleração de ~0,6 s, pico de ~0,15 s e frenagem mais longa (~0,5 s+). Deslocamento de 369 px. Curva aproximada: **ease-in-out com frenagem mais longa**, `cubic-bezier(0.55, 0, 0.25, 1)` (estimada a partir da medida). Duração da viagem ≈ 1,2–1,4 s.

## 2. Entradas e saídas (principais)
| Elemento | Tempo | Desconstrução | Curva |
|---|---|---|---|
| A · "Sua" | 0,033–0,100 | Opacidade 0 → 1 em 2 quadros (67 ms), cinza → preto (O) | linear (H) |
| A · "empresa" | 0,133–0,233 | Entra em rosa já grande, com **rastro horizontal** (motion blur) nos 2 primeiros quadros e assenta em 100 ms (O) | ease-out forte, tipo `expo.out` (H) |
| A · "até vende" | 0,200–0,300 | Surge por baixo de "empresa", com desfoque que limpa (O) | ease-out (H) |
| A · estrelas dos cantos | 0,067–0,400 | Opacidade 0 → 1 em ~330 ms, desfocadas e paradas (O) | ease-in-out (H) |
| A · pílula "$$$" | 0,600 | Aparece entre "empresa" e "até vende" (O) | — |
| A · flash da virada | 10,367–10,500 | A tela **estoura em luz branca** (vazamento de luz) por 2–3 quadros e revela o fundo creme; as estrelas entram junto (O) | — |
| A · "Não é" | 10,533–10,600 | Entra em rosa com desfoque, **6 quadros antes da fala** "não" (10,74) (M: tempos) | ease-out (H) |
| A · tarjas empilhadas | 12,5–14,7 | Tarjas (rosa e preta) com uma palavra cada entram uma por uma, levemente inclinadas, empilhando (O) | ease-out (H) |
| A · saída das tarjas | 15,233–15,300 | **Chicote horizontal**: as tarjas saem para a esquerda com motion blur forte em 2 quadros; corte para o preto com "2015" (O) | ease-in (H) |
| A · contador de anos | 15,33–16,5 | **Rolo vertical** (tipo caça-níquel) de anos 2015 → 2026, com desfoque de movimento vertical; pousa em 2026 vermelho (O) | ease-out longo (H) |
| A · grade de bonecos | 5,5–7,0 | Um boneco vermelho no centro; os cinzas aparecem em volta (stagger) (O) | — |
| A · ondas concêntricas | 7,5–10,3 | 3 anéis em volta de um boneco, com pontos que orbitam (O) | linear contínuo (H) |
| A · órbita de serviços | 25,0–32,0 | Gráfico no centro; ícones entram um a um sobre um círculo fino, no ritmo da lista falada (O) | mola leve (H) |
| B · blocos nascendo | 0,067–0,600 | O bloco principal cresce de 50 para 280 px em 10 quadros (333 ms). Incrementos por quadro: 10, 21, 29, 37, 44, 41, 19, 15, 9, 5 (M) → acelera e freia | **ease-in-out** ≈ `cubic-bezier(0.45, 0, 0.2, 1)` (M → estimada) |
| B · blocos vizinhos | 0,1–0,6 | Mesma animação, em stagger de ~2 quadros, partindo de pontos espalhados (O) | idem |
| B · números e barras | 2–15 | Porcentagens contam (8 → 40 → 57%; 0 → 22 → 100%) e as barras enchem junto (O) | ease-out (H) |
| B · revelação final | 12,9–14,0 | A câmera recua e mostra a grade inteira; segura ~1 s quase parada (M: 0,7 px/quadro) | ease-out (H) |

## 3. Transições (como uma cena leva à próxima)
| Tempo | Tipo | Coerência |
|---|---|---|
| A 1,43 | Corte com troca de fundo creme → carvão no início de "mas o digital" | Muda a cor **na conjunção adversativa** ("mas"): a cor segue o argumento |
| A 10,37 | **Flash de luz branca** de 3 quadros | Marca a virada "o problema não é…" |
| A 15,33 | **Chicote** horizontal para a esquerda + corte para o preto | O movimento das tarjas continua no rolo de anos (continuidade de energia) |
| A 32,40 | Corte para creme | Promessa ("tudo pensado para transformar") |
| A 39,10 | Corte para carvão | Fecho e logo |
| B 0,6–15,4 | **Sem cortes:** a câmera é a transição (viaja de um widget para o próximo) | Continuidade espacial total |
| B 15,60 | Corte seco para preto com logo | Assinatura |

## 4. Princípios de fluidez vistos
- **Nada nasce parado:** todo texto entra com desfoque ou rastro e assenta (A); todo bloco cresce de um ponto (B).
- **Stagger** curto (2–3 quadros) entre elementos de um mesmo grupo (A: palavras; B: blocos e ícones).
- **Continuidade de movimento** entre cenas: a direção do chicote vira a direção do próximo elemento (A 15,3).
- **Câmera viva** mesmo quando o conteúdo é estático (A: 0,1–0,8 px/quadro).
- **Pausa antes do fim:** B segura a revelação ~1 s antes do corte; A segura o logo ~4,6 s.
