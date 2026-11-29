# Biblioteca de componentes DARK RICO

Componentes reutilizáveis para os cortes (HyperFrames: HTML + GSAP), na identidade DARK RICO (manual §5A). Cada um recebe texto, número e tempos, e **já coloca o seu som** (sfx-kit, CC0) no quadro certo.

- Código: `marca.py` (classe `Cena`), sobre `hf3.py` (legenda karaokê, palavra-tela, risca, placar, fontes, tratamento dark) e `hf.py` (base).
- Demo: `demo.py` → `demo_componentes.mp4` (31,1 s, trecho real do Gabriel Breier com os 12 componentes).
- Regra do manual (§5): **montar os cortes com estes componentes antes de criar algo novo**; componente novo que der certo entra aqui.

## Como usar
```python
import sys; sys.path.insert(0, r"C:\Cortes\marca\componentes")
from marca import Cena, filtro_mudos
c = Cena(duracao)                       # 1080×1920, 30 fps
c.punch(0.0)                            # ...componentes, com tempos do vídeo editado
c.karaoke(palavras, chaves=("ideia",), ocultar=[(t0, t1)], fim_fala=t_ultima)
c.escrever(pasta_hf, base_mp4)          # depois: node plugin-cli.mjs render . -o saida.mp4 -f 30
# na mixagem final: ffmpeg ... -af filtro_mudos(c.mudos)   (silêncio do componente 12)
```
`palavras` = lista `{"w", "a", "b"}` com tempos já no vídeo editado (ex.: `palavras_editadas_v3.json`).

## Curvas (PADRAO-GERAL, medidas na REF-005)
- **Nascer** (elemento crescendo de um ponto): 333 ms, `cubic-bezier(0.45,0,0.2,1)` → no GSAP `power3.inOut` (aproximação).
- **Viagem** (câmera, linha que se desenha): 1,2–1,4 s, `cubic-bezier(0.55,0,0.25,1)` → `power2.inOut`.
- **Antecipação:** palavra na tela 2 a 4 quadros (≈ 0,10 s) antes da fala; na punchline até ~10 quadros.

## Componentes

| # | Componente | Método | Nível | Quando usar | Som |
|---|---|---|---|---|---|
| 1 | Legenda karaokê | `karaoke(palavras, chaves, ocultar, fim_fala)` | N1 | Sempre, o corte inteiro | — |
| 2 | Palavra-tela | `palavra(linhas, t0, t1, antecipa=.10, fonte=170)` | N2–N3 | 2 a 4 frases mais fortes: números, contrastes, punchline | whoosh (+ impacto opcional) |
| 3 | Curva dourada com marcadores | `curva(t0, t1, marcadores=[(texto, fração, t)], dur=1.0)` | N3 | Crescimento, evolução, "chegar lá", previsibilidade | riser + tique por marcador + brilho |
| 4 | Odômetro | `odometro(de, ate, t0, t_pousa, t1, sufixo, rotulo)` | N3 | Número que é prova ou contraste ("10×", "R$ 50 mi", anos) | whoosh + cliques + impacto no pouso |
| 5 | Lista de ícones (placar) | `lista(itens=[(rótulo, ícone, t)], t1, tam=130)` | N3 | Lista falada de 3 a 5 itens; cada item na sílaba tônica | tique por item |
| 6 | Negação | `negacao(html, t0, t_risca, t_cai, t1, resto=None)` | N2 | "Não é X", crença errada, erro | swish no risco + whoosh na queda |
| 7 | Luz dourada (virada) | `luz(t, dur=.55)` | N3 | Virada do argumento ("mas", "eu quero que…"), depois de um silêncio | whoosh 8 quadros antes + brilho |
| 8 | Órbita 3D de ícones | `orbita(centro_html, icones=[(ícone, t)], t0, t1)` | N4 | 1 vez por corte, no momento mais especial: "tudo gira em volta de X" | brilho + pop por ícone |
| 9 | Painel de vidro digitado | `painel(texto, t0, t1, dur_digita=.6)` | N2–N3 | Pergunta, frase-tese, citação curta | whoosh + teclas |
| 10 | Câmera | `punch(t, de=1.12)` / `respiro(t0, t1, ate=1.06)` | N1–N2 | Punch no quadro 0 e nas viradas; respiro nas frases emocionais | grave suave no punch |
| 11 | Troca de fundo/luz | `fundo(t0, t1, "frio" \| "ouro")` | N1–N2 | "frio" na fase do problema; "ouro" na solução/promessa | whoosh lento |
| 12 | Silêncio + corte | `silencio(t0, t1)` | N3 (preparação) | Logo antes do clímax ou da virada; 0,5–1,0 s | **mixagem muda** em `c.mudos`; impacto no corte |

Ícones em traço fino disponíveis (`ICON`): alvo, x, livro, raio, sobe, pessoa, relogio, check, estrela, chave.

## Distribuição recomendada num corte de 30–60 s
- N1 o tempo todo (karaokê, câmera).
- N2–N3: 1 a cada 3–5 s, sempre preso a uma palavra.
- **N4 uma vez só** (órbita), perto do clímax.
- Silêncio (12) + luz (7) juntos, na virada principal.

## Demo (`demo_componentes.mp4`)
| Tempo | Fala | Componente |
|---|---|---|
| 0,0 | "essa comparação…" | 10 punch + 11 fundo frio |
| 2,5–3,9 | "30 anos e você 20" | 2 palavra-tela |
| 4,1–5,4 | "comparação errada" | 6 negação |
| 5,5–7,6 | "você sempre vai se sentir inferior" | 10 respiro |
| 9,8–11,9 | "10 vezes mais tempo" | 4 odômetro (1 → 10×) |
| 13,8–16,3 | "tentativa, erro, aprendizado, ação, movimento" | 5 lista |
| 16,3–19,3 | "pessoas que têm a vida que você quer ter" | 8 órbita (N4) |
| 19,5–23,0 | "ao invés de inspiração, comparação" | 9 painel |
| 23,2–24,1 | (pausa) | 12 silêncio + corte |
| 24,1 | "Eu quero que você…" | 7 luz + 11 fundo ouro + 10 punch |
| 26,2–27,8 | "inspiração e não comparação" | 2 palavra-tela |
| 28,0–31,1 | "a pessoa conseguiu chegar lá" | 3 curva |
| todo | — | 1 karaokê |
