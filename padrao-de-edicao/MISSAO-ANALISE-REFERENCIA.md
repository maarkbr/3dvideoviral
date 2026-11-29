# MISSÃO — ENGENHARIA REVERSA DE EDIÇÃO, MOTION DESIGN E DIREÇÃO DE ARTE

Use este arquivo sempre que o dono mandar um vídeo de referência para estudo. Ele vale junto com o `MANUAL-DO-EDITOR.md` e o `licoes.md`.

**Nesta missão você NÃO edita nada.** Não mexa no vídeo original nem em arquivos de produção. Não construa animações antes de terminar e documentar a análise.

---

## 0. Objetivo em uma frase

Descobrir **como cada fala vira uma intervenção visual** (o que aparece, onde, com que cor, com que movimento, com que som, e por quê) e transformar isso em conhecimento verificável e reutilizável que eleve as nossas próximas edições, na **nossa identidade DARK RICO** (§5A do manual), nunca copiando a identidade de terceiros.

## 1. Regras da análise

- **O áudio é régua de tempo, não conteúdo.** Rode o whisper só para ter o tempo de cada palavra. Não escreva transcrição corrida, resumo nem análise do discurso. Cite só os trechos de fala necessários para explicar uma intervenção visual.
- **Honestidade:** nunca diga que viu "todos os quadros" se não viu. Separe **medido** (com número) de **observado** (visto no quadro) e de **hipótese**. Não invente HEX, curvas, fontes ou plugins.
- **Economia de tokens:** primeiro mapeie o vídeo com amostras baratas, depois gaste detalhe só onde há mudança visual. Não releia o que já leu.
- **Ferramentas:** use o que já está instalado (FFmpeg, Python com OpenCV/NumPy/Pillow, whisper.cpp, MediaPipe, Node/HyperFrames). Antes de instalar qualquer coisa nova, peça.

## 2. Método (etapas mensuráveis)

1. **Ficha técnica:** `ffprobe` (resolução, fps, duração, codecs), loudness (`ebur128`).
2. **Mapa do vídeo:** folhas de quadros a 2 quadros/s do vídeo inteiro com o tempo carimbado + detecção de cenas (`select='gt(scene,0.2)'`) + mapa de "quantidade de movimento" por segundo (diferença entre quadros com OpenCV). Isso aponta onde estão as animações.
3. **Tempo das palavras:** whisper com tempo por palavra (só como régua).
4. **Detalhe nas mudanças:** em cada trecho com mudança visual, extraia **todos os quadros** (ou no mínimo 30 por segundo) e examine entrada, ponto principal, permanência e saída de cada elemento.
5. **Medir movimento:** para os elementos principais, meça a posição, a escala e a opacidade quadro a quadro (rastreio por template matching, fluxo óptico ou caixa delimitadora) e **ajuste a curva** (linear, ease-out, ease-in-out, mola com overshoot). Informe início, pico, duração (em quadros e ms), trajetória e curva aproximada (ex.: `cubic-bezier(0.16, 1, 0.3, 1)`), dizendo se foi medido ou estimado.
6. **Medir cor:** em quadros representativos de cada cena, extraia a paleta por k-means (5 a 8 cores) com HEX e RGB e a porcentagem de área. Meça o contraste texto × fundo (razão WCAG) e a luminância e saturação médias por cena (`signalstats`). Anote como a paleta muda ao longo da narrativa.
7. **Som:** detecção de ataques (onsets) e espectrograma. Liste cada efeito (impacto, whoosh, riser, pop, interface, silêncio), o tempo, a intensidade relativa e o evento visual que ele acompanha (diferença em quadros entre som e imagem).
8. **Tipografia:** identifique a família (ou a mais parecida, dizendo que é hipótese), o peso, o tamanho em % da altura da tela, o espaçamento, a altura de linha, a posição, a área segura, o destaque, a animação e a sincronia com a fala (diferença em quadros).

## 3. O que analisar (checklist)

- **Composição:** posição, hierarquia, espaçamento, alinhamento, camadas (frente, meio, fundo), profundidade, área segura.
- **Motion:** posição, escala, rotação, opacidade, morphing, transformação de formas, path, máscaras, clipping, tracking, parallax, profundidade, partículas, ilustrações e infográficos animados.
- **Fluidez:** easing, overshoot, antecipação, follow-through, movimento secundário, stagger, motion blur, momentum, continuidade espacial.
- **Composição avançada:** elementos que entram por trás de outros, objetos interagindo com texto, tipografia que vira elemento visual, gráficos que se constroem, elementos que atravessam a tela, integração 2D/3D.
- **Câmera:** zoom, push/pull, pan, tilt, tracking, reenquadramento, câmera simulada, parallax. Para que serve cada movimento.
- **Transições:** como cada cena leva à próxima (match cut, graphic match, morphing, transição por movimento ou por elemento), coerência de cor e de direção do movimento.
- **Cor:** paleta principal, secundárias, destaque, contraste, temperatura, saturação, luminosidade, cor como conceito, cor que direciona o olhar, mudanças motivadas pela narrativa.
- **Legenda e tipografia:** tudo da etapa 8, mais a convivência com os gráficos (ela esconde algo? disputa espaço?).
- **Som:** tudo da etapa 7, mais pausas e silêncios estratégicos.
- **Identidade:** linguagem visual, personalidade, formas recorrentes, estilo de ilustração, padrões de movimento, texturas, tratamento de imagem. Separe o que é **exclusivo da referência** do que é **princípio reutilizável**.

## 4. O mais importante: fala → intervenção visual

Para cada trecho relevante, responda:
- o que a pessoa comunica, e qual palavra ou expressão merece destaque;
- qual conceito visual representa isso, e qual elemento aparece (aparência, posição, escala);
- qual movimento e animação ele faz, que cor recebe e como interage com o resto;
- como desaparece ou se transforma, e como se conecta à fala seguinte;
- qual o **nível de intensidade**:
  - **N1 discreto:** ajuste de enquadramento, legenda limpa, movimento sutil;
  - **N2 moderado:** destaque tipográfico, gráfico complementar, pequena ilustração, câmera perceptível;
  - **N3 alto impacto:** animação elaborada, gráfico explicativo, vários elementos, transição expressiva;
  - **N4 momento especial:** sequência complexa e cinematográfica que representa a ideia inteira.

Avalie também a **distribuição dos níveis** ao longo do vídeo: onde há respiro, onde há pico, e se os picos continuam especiais.

Depois, para os 5 momentos mais fortes, proponha **a nossa versão superior** (no estilo DARK RICO), com o mesmo nível de detalhe.

## 5. Engenharia reversa: como reproduzir

Para cada técnica relevante: resultado visual, como funciona, propriedades animadas, lógica temporal, curva, elementos gráficos necessários, cor e tipografia, ferramenta recomendada no nosso ambiente (HyperFrames/HTML + GSAP, Three.js, SVG, Canvas, CSS, FFmpeg, Remotion ou Blender só se já estiverem instalados e fizerem sentido), limitações e o jeito mais eficiente de implementar. Quando valer a pena, escreva um **trecho de código-base** (componente HTML/GSAP) pronto para reuso.

## 6. Entregáveis

Crie a pasta `padrao-de-edicao\REF-NNN\` (NNN = próximo número livre; veja o README) com:

| Arquivo | Conteúdo |
|---|---|
| `ANALISE_TECNICA.md` | Ficha técnica, método usado, o que foi medido × observado × hipótese, linha do tempo cronológica das cenas |
| `PALETA_E_DIRECAO_DE_ARTE.md` | Paleta por cena (HEX, RGB, % de área), contrastes medidos, lógica cromática, e **como traduzir para a nossa paleta dark** |
| `MOTION_DESIGN.md` | Desconstrução das principais animações (tempos em quadros e ms, trajetórias, curvas), câmera, transições e continuidade |
| `LEGENDAS_E_TIPOGRAFIA.md` | Sistema tipográfico, legenda, sincronia medida, convivência com os gráficos |
| `MAPA_DE_SINCRONIZACAO.md` | Tabela tempo × fala (trecho curto) × intervenção × movimento × cor e composição × som × nível × finalidade, mais os 5 momentos com a nossa versão superior |
| `SOM.md` | Lista de efeitos com tempo, tipo, intensidade e evento visual; silêncios |
| `TECNICAS_REPRODUZIVEIS.md` | Inventário: técnica → ferramenta → dificuldade → código-base ou receita → limitações |
| `folhas\` | As folhas de quadros mais úteis (PNG pequenos) para consulta futura |

Depois:
- atualize `padrao-de-edicao\PADRAO-GERAL.md` (crie se não existir) só com **princípios reutilizáveis** confirmados por esta e pelas referências anteriores. Característica de uma referência só não vira regra obrigatória: marque como "opção criativa";
- atualize o `README.md` com a nova referência;
- registre no `licoes.md` só o que o dono pedir ou criticar (descobertas da análise vão no PADRAO-GERAL, não nas lições).

## 7. Autoavaliação honesta (no fim do ANALISE_TECNICA.md)

Nota de 1 a 10 para a sua própria análise em: precisão temporal, observação dos quadros, profundidade de cor, profundidade de motion, mapa fala-visual, composição, legenda, viabilidade de implementação e clareza. Justifique cada nota e diga o que ficou de fora e por quê. Não infle as notas.

## 8. Relatório para o dono (curto, português simples)

- As 7 descobertas mais valiosas.
- As 5 técnicas que vamos adotar já no próximo corte (com o nível de intensidade de cada uma).
- O que da referência **não** vamos usar e por quê.
- Onde estão os arquivos.
- Envie os `.md` e as folhas PNG pequenas para o GitHub (nunca o vídeo) e abra a pasta da referência no Explorer.
