# Vinheta final da marca: EXPERIENCE

## VERSÃO 2 (atual): `experience_outro_v2_4k60.mp4`
- 2160×3840, 60 fps, **7,0 s**, H.264 (CRF 14), fundo preto, **com o design de som embutido** (AAC). Som separado: `experience_outro_v2_sfx.wav` (−18,0 LUFS, pico −6,4 dBTP).
- Emblema original da marca: `C:\Cortes\marca\experience_emblema.svg` (losango de linha fina com um "E" geométrico; a barra de cima vira uma seta de ascensão).
- Técnica estudada na REF-004 (ritmo, batidas, profundidade, silêncio antes do clímax). Nada do símbolo, do nome, das cores ou do texto da outra marca.
- Gerador: `fonte\gerar_outro_v2.py 2 60 delivery ..\experience_outro_v2_4k60.mp4` (o som é sintetizado e alinhado no mesmo código).

### Roteiro final (uma batida a cada 1–2 s)
| Tempo | Imagem | Som |
|---|---|---|
| 0,00–1,00 | Preto. O emblema se desenha em linha dourada no centro; um halo de 40 pontinhos se expande e some | Impacto grave suave + brilho agudo no quadro 0 |
| 1,00–2,10 | O emblema sobe e encolhe; "EXPERIENCE" (Cinzel, ~73% da largura) se revela letra por letra da esquerda para a direita, saindo do desfoque com rastro; a linha dourada se desenha; a luz dourada do fundo sobe de um canto | Sino/pluck em 1,00 s e eco em 1,26 s |
| 2,10–3,70 | A câmera inclina em 3D; um painel de vidro escuro sobe de baixo em perspectiva; "Construa no escuro." é digitada, cada letra passando de dourado para branco quente, com cursor | Whoosh na subida, toques de teclado em cada letra, riser suave cortado seco em 3,70 s |
| 3,70–4,20 | Tudo escurece | **Silêncio total** (medido: −91 dB) |
| 4,20–5,40 | Corte seco: emblema gigante brilhante girando, que encolhe com mola até o tamanho de logo; o nome sai de trás dele (máscara) com rastro de desfoque; linha embaixo | Impacto principal (grave + tom descendo) com 1 quadro de silêncio antes; whoosh curto em 4,67 s |
| 5,40–7,00 | O logo segura com o brilho respirando, push-in lento e partículas douradas em parallax; fade para preto a partir de 6,4 s | Cauda brilhante até o silêncio |

Fundo vivo o tempo todo: duas luzes douradas andando devagar entre os cantos, vinheta escura e grão fino.

### O que melhorou em relação à versão 1
- 6 batidas com som (a v1 tinha 1 movimento e nenhum som marcando nada).
- Profundidade: câmera em 3D, painel atravessando o quadro e partículas em 3 planos.
- Silêncio antes do clímax e um clímax de verdade (o emblema gigante).
- Menos espaço vazio: o nome passou de ~60% para ~73% da largura, e o emblema dá ponto de foco.
- Símbolo próprio da marca, reutilizável.

### Frase
**Escolhida: "Construa no escuro."** (continuidade com a v1 e com o clima "noite, foco, ambição").
Outras opções (até 4 palavras): "Constância compra liberdade." · "O longo prazo vence." · "Ninguém vê o alicerce." · "Silêncio. Disciplina. Resultado."

### Notas da prévia (2 rodadas)
Impacto 8,5 · elegância 9 · modernidade 8,5 · leitura no celular 8,5 · sincronia de som e imagem 9 · vontade de ver de novo 8,5.
Rodada 1 corrigiu o "E" do emblema, que não aparecia (degradê SVG em linha reta), e aumentou o nome.

### Como encaixar no CapCut (v2)
1. Termine o corte (versão `_sem-musica`, sem vinheta) ~0,5 s depois da última frase.
2. Cole `experience_outro_v2_4k60.mp4` logo depois. Ela já tem o som; se não quiser os efeitos, silencie o clipe. Transição opcional: "Dissolver" de 0,3 s.
3. A música do corte continua por cima: fade-out de ~3,5 s que **termine em 3,7 s da vinheta** (no começo da pausa). Assim o silêncio antes do clímax fica limpo, e o impacto e o logo ficam só com o design de som. Alternativa mais suave: música bem baixa (−12 dB) até o fim, com fade-out terminando em 7,0 s.
4. O último quadro já é preto: corte o projeto no fim da vinheta.

---

## Versão 1 (mantida): `experience_outro_4k60.mp4` + `experience_outro_sfx.wav`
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
