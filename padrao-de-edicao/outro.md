# Vinheta final da marca: EXPERIENCE

Arquivos em `C:\Cortes\marca\outro\`:
- `experience_outro_4k60.mp4`: 2160×3840, 60 fps, 6,0 s, H.264 (CRF 14, perfil high), fundo preto, **sem áudio**.
- `experience_outro_sfx.wav`: só os efeitos (48 kHz, 24 bits, 6,0 s, −21 LUFS, pico −4,4 dBFS). Sem música.
- `fonte\gerar_outro.py`: gera e renderiza a vinheta de novo (HyperFrames). Ex.: `python gerar_outro.py 2 60 delivery ..\experience_outro_4k60.mp4`.

## Conceito vencedor: "A linha que acende o nome"

Escolhido pela descrição, sem renderizar prévias, como foi pedido. Os três conceitos que pesei:

| Conceito | Impacto | Elegância | Legível no celular | Dark rico | Ver de novo | Média |
|---|---|---|---|---|---|---|
| **A · Linha que acende** (linha dourada se desenha; o nome sobe de trás dela e as letras se abrem; brilho passa pelo dourado) | 8,5 | 9,5 | 9 | 9,5 | 8,5 | **9,0** |
| B · Tracking puro (letras surgem com desfoque, sem linha) | 7,5 | 9 | 9 | 9 | 7,5 | 8,4 |
| C · Partículas que formam o nome | 9 | 7 | 8 | 8 | 8 | 8,0 (risco de parecer efeito pronto) |

**Linha do tempo (6,0 s):**
| Tempo | O que acontece |
|---|---|
| 0,0–0,6 s | Sobe do preto. Poeira dourada fina em 3 profundidades (as próximas sobem mais rápido: parallax) e uma luz quente subindo do centro |
| 0,6–1,4 s | Uma linha dourada fina se desenha do centro para as pontas |
| 1,05–2,75 s | "EXPERIENCE" sobe de trás da linha, saindo do desfoque, com as letras se abrindo devagar (0 → 14 px) |
| 2,2–3,1 s | Um brilho de luz passa pelo dourado e a linha brilha junto |
| 3,0–3,9 s | A frase entra palavra por palavra, em branco quente |
| 3,9–4,8 s | Tudo segura. As letras continuam se abrindo bem devagar (até 17 px) e o push-in continua |
| 4,8–6,0 s | Fade lento para **preto total** (o último quadro é preto) |

Câmera com push-in contínuo (1,00 → 1,07) do começo ao fim. Grão de filme leve (7%) e vinheta escura nas bordas. Nada de glitch, explosão ou giro.

## Frase
**Escolhida: "Construa no escuro."** Fala de disciplina e longo prazo (trabalhar quando ninguém está vendo) e casa com o clima "noite, foco, ambição", sem cara de frase de coach.

Outras opções:
1. "Silêncio hoje. Resultado depois."
2. "O longo prazo é seu."
3. "Disciplina é o atalho."
4. "Ninguém vê o alicerce."

## Fontes e cores
- Nome: **Cinzel** SemiBold (600), 100 px no desenho de 1080 (200 px no 4K). Licença OFL, em `C:\Cortes\_ferramentas\fontes\Cinzel\` (com `OFL.txt`).
- Frase: **Inter Light** (300), 40 px (80 px no 4K), caixa alta, espaçamento de 0,38em.
- Cores (§5A do manual): fundo #050505; dourado do nome em degradê #8E6F33 → #C9A45C → reflexo #FFF4DA; linha e partículas #E8CF8F; frase #F2F0EA.
- Tudo dentro da área segura: o nome em y ≈ 820–1010, a frase em y ≈ 1052 (no desenho de 1920), com o centro horizontal livre dos 12% da direita.

## Sons (`experience_outro_sfx.wav`, todos CC0 do sfx-kit)
Grave de entrada (`boom-drop-soft` + `bass-rumble-long`) em 0 s; subida curta (`riser-1s-soft`) de 0,1 s a 1,1 s; brilho no reveal (`shimmer-medium-soft`) em 1,05 s; brilho no light sweep (`shimmer-short-sparkle`) em 2,25 s; cauda longa (`shimmer-long-soft`) a partir de 2,9 s, com fade até o silêncio em 6,0 s.

## Como encaixar no CapCut
1. **Onde cortar o corte:** termine na última frase dele mais ~0,5 s de respiro. Use a versão `_sem-musica` do corte, sem a vinheta (lição 17).
2. **Vinheta:** coloque `experience_outro_4k60.mp4` logo depois, na mesma faixa de vídeo. Para uma entrada mais suave, use a transição "Dissolver" de **0,3 a 0,5 s** entre o último quadro do corte e a vinheta.
3. **Efeitos (opcional):** solte `experience_outro_sfx.wav` numa faixa de áudio, alinhado ao começo da vinheta. Volume de 70 a 100%.
4. **Música por cima:** a música do corte **continua** sobre a vinheta. No clipe da música, ponha um **fade-out de 4 a 6 s** que termine junto com o fim da vinheta (no 6,0 s dela). Para um fim mais cinematográfico, segure a música no volume normal até ~1,5 s dentro da vinheta e faça o fade-out nos 4,5 s restantes.
5. **Fim:** o último quadro da vinheta já é preto. Não precisa de fade de vídeo extra; corte o projeto exatamente no fim dela.
6. Exportar em 1080×1920, 30 ou 60 fps. O CapCut reduz o 4K sozinho, sem perder qualidade.
