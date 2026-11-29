# Biblioteca de componentes DARK RICO — v2

Componentes reutilizáveis para os cortes (HyperFrames: HTML + GSAP), identidade DARK RICO (manual §5A), com as regras das **lições 18–25**.
**Use a v2 (`marca2.py`).** A v1 (`marca.py`) fica só como histórico.

| Arquivo | O que é |
|---|---|
| `prepara_base.py` | Prepara o trecho: tratamento de cor único + fundo −1 EV pela máscara da pessoa (`base.mp4`), pessoa recortada com alfa (`pessoa.webm`, para texto **atrás** dela) e caixa do rosto por quadro (`rosto.json`, MediaPipe + 8%) |
| `marca2.py` | Classe `Cena` com os 12 componentes, a legenda nova e os níveis de brilho |
| `portoes2.py` | Portões novos: (a) rosto livre, (b) luminância do rosto ±8%, (c) legenda sem final proibido, (d) contraste ≥ 7:1 |
| `demo2.py` | Demo v2 → `demo_componentes_v2.mp4`; `--portao` gera a silhueta para o portão (a) |
| `comparacao_v1_v2.png` | v1 (em cima) × v2 (embaixo) nos mesmos 8 instantes |

## Fluxo
```bat
python prepara_base.py trecho.mp4 pasta            :: base.mp4, pessoa.webm, rosto.json
python demo2.py --rascunho                         :: prévia
python demo2.py --portao                           :: silhueta para o portão (a)
python demo2.py                                    :: final
python portoes2.py final.mp4 pasta\silhueta.mp4 pasta
```
```python
from marca2 import Cena
c = Cena(duracao, "pasta/rosto.json", cortes=[...])       # cortes = tempos das emendas no vídeo editado
c.palavra([('30 anos <span style="color:#E8CF8F">× 20</span>', 2.50, "#F2F0EA")], 2.45, 3.95, nivel=3)
c.camera(punches=[(2.40, 1.06)]); c.legenda(palavras, chaves=("ideia",))
c.escrever(pasta_hf, "base.mp4", "pessoa.webm")
```

## Camadas
base tratada → escurecimento só do **fundo** → elementos **atrás** da pessoa → **pessoa recortada** → elementos na frente → luz/flash → **legenda** → grão. Escurecer o fundo nunca muda o rosto.

## Regras fixas (resumo das lições 18–25)
- **Legenda:** tudo #F2F0EA a 100%; a palavra falada ganha escala 1,08 (90 ms) → 1,00 (160 ms) e brilho branco; 1 dourada por frase com brilho dourado; sombra difusa + contorno de 2 px, sem caixa; Inter Black 62 px, −1%, 1,05; **quebra por sentido** (2–5 palavras, nunca termina em palavra proibida, número junto da unidade); entrada 140 ms, saída 100 ms; y ≈ 1300; some quando há texto grande.
- **Rosto livre:** cada componente consulta `Cena.caixa(t0, t1)` e se posiciona acima da cabeça (`topo_livre`: testa − 150 px de cabelo), nas laterais ou **atrás** da pessoa.
- **Brilho por nível:** N1 nenhum · N2 fixo 12 px/30% · N3 pulso 70% → 35% + faixa de luz em 350 ms · N4 bloom 28 px/80% + partículas (600 ms) + flash de +12% em 3 quadros.
- **Um foco por vez**, ~1,5 s entre componentes; num corte: máx. 1 N4, 2–3 N3.
- **Câmera:** respiração 1,00 → 1,04 em cada plano; punch-in só nos N3/N4.
- **Som:** N2 tique (0,16), N3 whoosh + impacto leve (0,28), N4 impacto grave + cauda (0,42) → −18 a −24 dB da voz depois do master.
- **Sem barra de progresso.** Área segura: fora dos 8% de cima, 20% de baixo e 12% da direita.

## Componentes

| # | Componente | Método | Nível | Onde fica | Som |
|---|---|---|---|---|---|
| 1 | Legenda | `legenda(palavras, chaves, y=1300)` | N1 | y ≈ 1300 | — |
| 2 | Palavra-tela | `palavra(linhas, t0, t1, nivel=3, fonte=150, antecipa=.10, atras=True)` | N2–N3 | **atrás** da pessoa, acima da cabeça | whoosh + impacto leve |
| 3 | Curva dourada | `curva(t0, t1, marcadores=[(texto, fração, t)], nivel=3, dur=.9)` | N3 | acima da cabeça | whoosh + tique por marcador |
| 4 | Odômetro | `odometro(de, ate, t0, t_pousa, t1, nivel=4, fonte=300, sufixo="×")` | N3–N4 | **atrás** da pessoa | cliques + impacto grave + cauda (N4) |
| 5 | Lista de ícones | `lista(itens=[(rótulo, ícone, t)], t1, nivel=2, y=1120, tam=96)` | N2 | tronco, abaixo do rosto | tique por item |
| 6 | Negação | `negacao(palavra, t0, t_risca, t_cai, t1)` | N2 | acima da cabeça | tique no risco + swish na queda |
| 7 | Luz dourada | `luz(t, dur=.4, intensidade=.30)` | N3 | borda oposta ao rosto | whoosh antes + brilho |
| 8 | Órbita 3D | `orbita(centro_html, icones=[(ícone, t)], t0, t1)` | N3 (N4 se for o único) | **atrás**, acima da cabeça | pop por ícone + brilho |
| 9 | Painel de vidro | `painel(texto, t0, t1, dur_digita=.9)` | N2 | tronco; legenda some | whoosh + tecla por letra |
| 10 | Câmera | `camera(punches=[(t, escala)])` | N1–N2 | — | — |
| 11 | Fundo | `fundo(t0, t1, "frio" \| "ouro")` | N1–N2 | só no fundo | whoosh lento |
| 12 | Virada | `virada(t0, dur=.35)` | preparação | tela a 30%, voz continua, **música e efeitos mudos** (`mudos_musica`) | impacto grave no fim |

Ícones (`ICON`): alvo, x, livro, raio, sobe, casa, avião, cifrão, coração, troféu.

## Demo v2 (`demo_componentes_v2.mp4`, 31,1 s)
| Tempo | Fala | Componente |
|---|---|---|
| 0–7,6 | fase do problema | 11 fundo frio |
| 2,4–3,9 | "30 anos e você 20" | 2 palavra-tela N3 (atrás) |
| 9,8–11,9 | "10 vezes mais tempo" | 4 odômetro **N4** (atrás) |
| 13,7–16,3 | "tentativa, erro, aprendizado, ação, movimento" | 5 lista N2 (4 na tela) |
| 17,8–20,0 | "a vida que você quer ter" | 8 órbita N3 (casa, avião, cifrão, coração) |
| 21,4–22,8 | "ao invés de inspiração, comparação" | 9 painel N2 |
| 23,15–23,5 | (antes da virada) | 12 virada |
| 24,1 | "Eu quero que você…" | 7 luz + 11 fundo ouro + punch |
| 26,6–27,9 | "não como comparação" | 6 negação |
| 29,4–31,1 | "conseguiu chegar lá" | 3 curva N3 |
| todo | — | 1 legenda + 10 câmera (respiração por plano) |
