# PADRÃO DE EDIÇÃO — REFERÊNCIA 002

Extraído de [REF-002-analise.md](REF-002-analise.md). **Soma-se** ao [PADRAO-REF-001.md](PADRAO-REF-001.md): onde os dois falam da mesma coisa, vale o mais específico para o vídeo em questão.
Foco: **cortes verticais 9:16** de finanças, negócios e mentalidade.

---

## 1. Princípios novos (além da REF-001)

1. **Cada frase forte vira uma imagem própria.** Não basta uma pílula com a palavra: procure a metáfora visual da frase ("todos os dias" = barra de dias, "genérico" = clones, "90%" = waffle enchendo).
2. **Prova antes da promessa.** Se o criador mostra um resultado, o resultado aparece antes da explicação.
3. **A cor do fundo acompanha o argumento.** Claro para a promessa e o contexto, escuro para a causa ou o dado duro, e de volta. No máximo 2 trocas por corte curto.
4. **Tela vazia de propósito** na virada ("Mas a realidade…"): 0,5–1 s só com o texto, sem nada atrás.
5. **Trilha marca o modo.** Música por baixo da parte "vitrine", silêncio na parte "explicação". Nos cortes curtos a trilha costuma ir do início ao fim, mas pode **sumir de propósito** na frase mais séria.

## 2. Biblioteca de componentes (novos)

| Componente | Quando usar | Especificação |
|---|---|---|
| **Marca-texto sincronizado** | Citação, manchete, print de post, frase que será contestada | Faixa amarela (#FFE14D) ou laranja que cresce da esquerda em 250 ms, no tempo exato da palavra |
| **Karaokê de leitura** | Listas, agenda, frase-tese em tela | Texto inteiro aparece em cinza (#BDBDBD) e cada palavra fica preta ou branca no instante em que é falada |
| **Waffle 10×10** | Porcentagens ("10% dos brasileiros…", "90% perdem dinheiro") | Grid de 100 células, preenchimento em onda (15 ms por célula), número contando junto. Duas cores para comparar |
| **Contador + anel/barra** | Tempo, prazo, meta, rendimento | Anel SVG ou barra; o número conta com desaceleração; muda de cor ao atingir a meta |
| **Palavra riscada que cai** | Negar algo ("**im**possível", "sem taxa", "sem extensão") | Traço vermelho cresce em 150 ms; o pedaço riscado cai com gravidade e giro (400–600 ms) |
| **Transformação de texto** | Passar de uma ideia para a seguinte sem corte | Letras trocam com desfoque cruzado em ~300 ms |
| **Título que vira cabeçalho** | Abrir uma lista ou seção | Entra grande (palavra por palavra), encolhe para ~35% e sobe para o topo em 400 ms |
| **Antes × depois lado a lado** | Expectativa × realidade, errado × certo, "o que você vê × o que acontece" | Dois cartões com rótulo em pílula; o "errado" leva carimbo X vermelho com tremor |
| **Clones em grade** | Mostrar algo genérico, repetitivo, massificado | O cartão se duplica em 3×3 com 40 ms entre clones e depois desbota |
| **Mural com foco** | "Todo mundo está falando disso", "milhares de…" | Colunas rolando ao fundo com blur, um item nítido à frente (escala 1,1 + sombra) |
| **Ícone literal da fala** | Objeto concreto citado ("café", "cofre", "carro", "casa") | Ícone em traço simples, com mola, ao lado da frase. No máximo 2 por corte |
| **QR code / chamada fixa** | Só quando há link para divulgar (nunca em corte de terceiros sem autorização) | Canto inferior direito, fora da área da interface do app |

## 3. Legenda (atualização)

- O **karaokê** (cinza → cor da palavra falada) é a nossa legenda padrão para frases de impacto: 3 a 6 palavras na tela, a palavra da vez acende.
- Para falas rápidas, continua valendo 1 a 3 palavras por vez (REF-001).
- Marca-texto amarelo só em **1 expressão por frase**, a que carrega o argumento.

## 4. Som (atualização)

- Trilha por baixo da voz em cortes curtos, de −24 a −30 dB em relação à voz, com abaixamento automático quando a voz entra.
- **Efeito sonoro em cada evento visual importante** (contador terminando, carimbo, palavra caindo, troca de fundo). É o que a REF-002 mostra nos melhores exemplos (showreel do Claude, Steve Jobs).
- Nada de música com letra por baixo de fala.
- Final em **−14 LUFS** (a REF-002 entrega −16,5; a REF-001, −19,6).

## 5. Processo de produção (obrigatório a partir de agora)

Aprendido do conteúdo da aula e adaptado ao nosso fluxo:

1. **Referência primeiro.** Antes de animar, confirmar a referência visual (a deste padrão ou uma que você mandar).
2. **Tabela de batidas para aprovação.** Antes de renderizar, eu entrego uma tabela com cada momento do corte:
   `tempo | fala | o que aparece | componente | som`.
   Você aprova ou ajusta. Mudar a tabela custa segundos; renderizar de novo custa minutos.
3. **Laço de autocrítica.** Renderizo quadros-chave, dou nota de 1 a 10 em: sincronia, legibilidade, enquadramento, ritmo, som, acabamento. Conserto os 3 piores e repito até tudo passar de 8. Só então renderizo o vídeo inteiro.
4. **Memória da marca.** Depois do primeiro corte aprovado, salvo a identidade (fontes, cores, componentes, posição da legenda) num arquivo, e os próximos cortes saem iguais.
5. **Dados reais.** Logos, prints e números vêm da fonte real, conferidos.

## 6. Erros a evitar (vistos na REF-002)

- **Quadro parado por mais de 3 s** enquanto a pessoa fala (o diagrama de 1:48–3:18 ficou ~90 s igual). Diagramas devem se montar por partes, no ritmo da fala.
- **Texto pequeno rolando** (prompts lidos em tela por 1–3 minutos). Em vertical, isso é fatal: use zoom na linha lida + marca-texto, ou troque por um resumo em pílulas.
- Trocar de layout sem motivo.
- Tomar a opinião de uma fonte como fato (ex.: "HTML puro é melhor que HyperFrames" é uma hipótese a testar, não uma regra).

## 7. Paleta de referência (para variar da REF-001)

| Nome | Valor aprox. | Uso |
|---|---|---|
| `--palco` | #F4F4F6 + manchas desfocadas azul (#A9C4FF) e pêssego (#FFD3B5) | Fundo claro |
| `--tinta` | #111111 | Texto principal |
| `--azul` | #2F5BFF | Pílulas, números, dado "A" |
| `--laranja` | #FFA51F | Dado "B", meta atingida, marca-texto de destaque |
| `--marinho` | #06123A → #0B2A8C (gradiente) | Fundo do "dado duro" |
| `--vermelho` | #E5322D | Risco, X, erro |
| `--marca-texto` | #FFE14D | Destaque de citação |

A REF-001 (escuro + ciano) e a REF-002 (claro + azul/laranja) são **duas identidades possíveis**. Para os nossos cortes, escolho uma por canal ou por criador, e não misturo as duas no mesmo vídeo.
