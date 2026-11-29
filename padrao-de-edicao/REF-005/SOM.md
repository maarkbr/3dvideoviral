# REF-005 — Som

Ataques medidos por spectral flux (força = múltiplo do limiar; RMS em dBFS no instante). Eu não ouço o áudio: o **tipo** do som é hipótese pelo formato (pico curto e agudo = clique/pop; grave = impacto), cruzado com o evento visual no mesmo instante.

## Vídeo A (locução + trilha baixa + efeitos)
- 80 ataques em 45 s (~1,8 por segundo). A maioria coincide com sílabas fortes da locução; a trilha fica ~15 dB abaixo da voz (M).
- Ataques fortes (≥ 1,45× o limiar) que coincidem com eventos visuais:

| Tempo | Força | Evento visual no mesmo instante | Diferença | Tipo (H) |
|---|---|---|---|---|
| 4,50 s | 1,80× | Marcadores $30M/$50M surgindo no gráfico | ~0 quadros | pop/clique |
| 7,99 s | 1,46× | "+Leads" e as ondas | ~0 | whoosh curto |
| 9,05 s | 1,58× | "E dominam a atenção" | ~0 | impacto |
| 10,09 s | 1,47× | Pouco antes do flash da virada (10,37) | som **8 quadros antes** | riser/whoosh de entrada |
| 13,16 s | 1,55× | 2ª tarja entrando | ~0 | pop |
| 15,31 s | 1,50× | Chicote → rolo de anos | 0–1 quadro | whoosh |
| 17,94 / 18,45 s | 1,50× / 1,73× | Etiqueta "R$50Mi" e "50 milhões" falado | ~0 | impacto/pop |
| 35,13 s | 1,57× | "Faturamento" entrando | ~0 | pop |
| 39,31 s | 1,54× | Troca para carvão + "Precisa de marketing" | ~6 quadros depois do corte | impacto |

- **Silêncio:** não há silêncio de verdade (LRA 1,7 LU, muito comprimido); o áudio estoura (+0,8 dBFS).

## Vídeo B (só música + efeitos de interface)
- Sequências rítmicas de ataques fracos e regulares a cada ~0,16 s: **1,85–2,33 s** (5 toques) e **4,82–5,79 s** (7 toques), enquanto os dias do calendário e as barras da bateria acendem um por um → **"tique" de interface por item que acende** (H).
- Ataques fortes isolados: 1,54 s (−8,9 dB) e 4,39 s (−7,6 dB), na troca de widget (H: whoosh/impacto suave).
- 14 s: os ataques param (a câmera também para) → silêncio relativo antes do corte para o logo.
- Áudio estoura (+0,4 dBFS).

## Princípios reutilizáveis
1. **Um toque de interface por item que acende** (lista, calendário, barra), num ritmo regular de ~6 por segundo. No nosso placar de X e na lista de checks, um toque por item.
2. **Som do clímax/virada entra alguns quadros antes da imagem** (A 10,09 → 10,37): o riser prepara o flash.
3. **Parar o som junto com a câmera** antes do fim deixa o corte para o logo mais forte.
4. Não copiar: áudio estourado e sem dinâmica (LRA 1,7). O nosso master é −14 LUFS e pico ≤ −1 dBTP.
