# REF-005 — Legendas e tipografia

## Sistema tipográfico do vídeo A (o B não tem texto narrativo)
| Item | Observado / medido |
|---|---|
| Família | Sans geométrica muito pesada, tipo **Poppins / Montserrat ExtraBold–Black** (hipótese) para tudo; uma script/manuscrita só em detalhes (círculo e sublinhado feitos à mão em "Marketing" e "vende!") |
| Hierarquia | 3 pesos de tamanho por quadro: palavra de apoio pequena (~3% da altura do quadro do aparelho), **palavra-chave grande (~6–8%)** e complemento pequeno abaixo/ao lado. Ex.: "Sua" (pequena) / **"empresa"** (grande, rosa) / "até vende" (pequena) |
| Composição | Bloco de texto **empilhado e encaixado** (as palavras pequenas se apoiam nas grandes, alinhamento misto esquerda/direita), centralizado no aparelho |
| Cor | Palavra de apoio em preto (no creme) ou branco (no carvão); **palavra-chave no acento** |
| Espaçamento | Entrelinha muito justa (~0,85–0,9), letras com tracking levemente negativo (H) |
| Animação | Palavra a palavra, no ritmo da fala; a palavra-chave entra com rastro/desfoque e escala (ver MOTION_DESIGN) |
| Quantidade | 2 a 6 palavras por tela; cada tela dura 1–4 s |

## Sincronia texto × fala (medida pelos tempos do whisper e das folhas)
| Momento | Fala (início da palavra) | Texto na tela | Diferença |
|---|---|---|---|
| "Sua" | 0,03 s | 0,033 s | 0 quadros |
| "empresa" | 0,20 s | 0,133 s | texto **2 quadros antes** |
| "Não é" | 10,74 s | 10,533 s | texto **6 quadros antes** |
| "Indústrias" | 21,58 s | ~21,5 s | ~0–2 quadros antes |
| "vende!" | 40,18 s | ~39,5 s | texto **~20 quadros antes** (antecipa a punchline) |
| "2026" | 15,39 s | o rolo pousa em 2026 em ~16,5 s | texto **~1,1 s depois** (o rolo é a "construção" do número) |

**Leitura:** a palavra-chave aparece **um pouco antes** de ser dita (2 a 6 quadros); na punchline, a antecipação é maior. Nunca atrasa, exceto no contador, que é proposital.

## Legenda × gráficos
- **Não há legenda separada:** o texto da tela **é** a legenda e o gráfico ao mesmo tempo (tipografia cinética). Nada disputa espaço.
- Nos trechos com ícones (setores, órbita), o texto vira rótulo curto (1 palavra) colado no ícone.

## Fraquezas
- Texto pequeno demais para celular em vários quadros: o aparelho ocupa ~55% da largura do vídeo, e as palavras de apoio ficam com ~2% da altura total do vídeo.
- Mistura de alinhamentos, às vezes torta (por causa da perspectiva).

## Para nós (DARK RICO)
- Manter a nossa legenda karaokê (manual §6) como base e usar a **hierarquia de 3 tamanhos** só na **palavra-tela** (PADRAO-REF-003): apoio pequeno em branco quente, palavra-chave grande em dourado, complemento pequeno.
- Palavra-chave **2 a 4 quadros antes da fala**; na punchline, até ~10 quadros antes.
- Tamanhos mínimos: apoio ≥ 42 px de altura de letra em 1080×1920; palavra-chave ≥ 110 px.
