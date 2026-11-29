# REF-005 — Mapa de sincronização (vídeo A)

Fala só em trechos curtos (régua de tempo). Nível: N1 discreto · N2 moderado · N3 alto impacto · N4 momento especial.

| Tempo | Fala (trecho) | Intervenção | Movimento | Cor e composição | Som | Nível | Finalidade |
|---|---|---|---|---|---|---|---|
| 0,03 | "Sua empresa até vende" | Palavras empilhadas, "empresa" grande + pílula "$$$" + estrelas nos cantos | Palavra a palavra; "empresa" com rastro | Creme; acento rosa só em "empresa" | Ataque em 0,44 (sílaba forte) | N2 | Gancho: fala com o dono da empresa |
| 1,54 | "mas o digital ainda não virou" | "Digital" grande | Entra com desfoque | **Troca para carvão** no "mas" | — | N2 | A cor vira junto com o argumento |
| 2,88 | "uma máquina previsível de crescimento" | "Máquina" + **linha de gráfico neon que cresce** com marcadores $10M/$30M/$50M | Linha se desenha subindo; marcadores pulam | Rosa neon com brilho no carvão | 4,50 (1,8×) nos marcadores | N3 | Transforma "máquina previsível" numa curva que sobe |
| 4,94 | "enquanto isso" | Estrela grande gira e cruza | Rotação + escala | Rosa | 4,87 | N2 | Respiro entre ideias |
| 5,5–7,0 | "concorrentes menores aparecem mais" | **Grade de bonecos cinza com 1 vermelho** no centro | Bonecos em stagger | 1 elemento colorido no meio da multidão | — | N3 | "Aparecer mais" = ser o único colorido |
| 7,5–10,3 | "captam mais leads e dominam a atenção" | "+Leads" + **ondas concêntricas** em volta de 1 boneco | Anéis e pontos orbitando | Rosa sobre carvão | 7,99 / 9,05 | N3 | "Atenção" = ondas irradiando |
| 10,34 | "O problema não é…" | **Flash de luz** → creme; "Não é" + ícone de celular com X | Flash de 3 quadros; texto com desfoque | Creme, rosa | Riser 10,09 (antes do flash) | N3 | **Virada do argumento** marcada por luz |
| 10,99 | "falta de produto" | "Falta de **PRODUTO**" + cartão de produto (caixa, preço) | Cartão entra e some | Creme; PRODUTO rosa | — | N2 | Mostra o que **não** é o problema |
| 12,03–15,12 | "é falta de posicionamento, estratégia e execução" | **Tarjas empilhando** (rosa/preta), uma por palavra | Entram inclinadas, uma por uma | Tarjas alternam rosa e preto | 13,16; 13,75; 13,98 | N3 | Lista de 3 = 3 tarjas, no ritmo da fala |
| 15,32 | "Só em 2026" | **Rolo de anos** 2015 → 2026 | Chicote de saída + rolo vertical com desfoque | Preto; 2026 em vermelho | 15,31 (whoosh) | N3 | O tempo passando até o ano da prova |
| 17,31–18,5 | "mais de 50 milhões em faturamento" | Etiqueta "R$50Mi" colada em 2026 | Pop | Etiqueta vermelha | 17,94 / 18,45 | N2 | Número = selo |
| 19,5–21,3 | "através do marketing digital" | "Marketing Digital" + seta desenhada à mão | Seta se desenha | Preto, acento | — | N2 | Liga o número à causa |
| 21,58–24,8 | "indústrias, incorporadoras, distribuidores e lojistas" | **Ícone por setor** em círculo vermelho, um por palavra | Círculo encolhe e o ícone assenta | Ícone creme no círculo vermelho | 22,26; 22,63; 24,15 | N3 | Lista falada = sequência de ícones, 1 por palavra |
| 24,98–32,3 | "estratégias que unem tráfego, social, SEO, IA, leads" | **Órbita**: gráfico no centro e ícones de serviço entrando no círculo | Ícones entram um a um na órbita | Rosa, estrelas desfocadas nos cantos | Ataques a cada ~1 s | N4 | "Unem" = tudo girando em volta do crescimento |
| 32,42 | "tudo pensado para transformar a atenção em faturamento" | "Transformar" + gráfico de barras desfocado → "Atenção → **Faturamento**" com barra que enche | Barra enche | Creme | 35,13 | N2 | Transformação = barra que enche |
| 36,04 | "empresa séria não precisa de marketing bonito" | "empresa **séria**"; "Marketing bonito" com **círculo à mão** | Círculo se desenha | Creme, rosa | 37,20 | N2 | Ironia: "bonito" circulado |
| 38,87 | "precisa de marketing que vende" | "**vende!**" sublinhado à mão, 20 quadros antes da fala | Sublinhado se desenha | **Troca para carvão** (39,10) | 39,31 | N3 | Punchline com troca de cor |
| 40,94 | "clique agora…" | Logo segura até o fim | Câmera respira | Carvão | — | N1 | Assinatura + chamada |

**Distribuição dos níveis:** N2–N3 o vídeo inteiro (praticamente sem N1). Picos: gráfico da máquina (3–5 s), virada com flash (10,4 s), rolo de anos (15,3 s) e **órbita** (25–32 s, o único N4). Os respiros são curtos ("enquanto isso" e o cartão de produto). **Ponto fraco:** com tudo em N2–N3, o N4 não se destaca tanto quanto poderia.

---

## Os 5 momentos mais fortes, na nossa versão superior (DARK RICO)

### 1. "Máquina previsível de crescimento" → curva que sobe (N3)
**Nossa versão:** sobre o criador escurecido, uma **linha dourada fina (#E8CF8F, 3 px, brilho de 12 px)** se desenha da esquerda para a direita (`stroke-dashoffset`, 900 ms, `power2.inOut`), subindo em degraus suaves. Em cada degrau, um **marcador em pílula de vidro escuro** com o número em branco quente pula (escala 0,6 → 1, `back.out(2)`), com um tique dourado de som por marcador. A palavra "crescimento" entra 3 quadros antes da fala, em dourado itálico. A linha termina numa seta e **segura 0,5 s** antes de sair com blur.

### 2. Virada "o problema não é…" → flash de luz (N3)
**Nossa versão:** em vez de flash branco, um **vazamento de luz dourada** (gradiente radial #E8CF8F a 70% → 0) atravessa o quadro em 4 quadros, da esquerda para a direita, e revela o **carvão com a palavra-tela** "NÃO É" (Inter Black 160 px, branco quente) + o item negado riscado em cinza. Riser suave **8 quadros antes**; corte do som no pico da luz.

### 3. Lista falada → um ícone por palavra (N3)
**Nossa versão:** para cada item da lista, um **ícone em traço fino dourado** (SVG, 2 px) nasce do centro com o círculo de vidro escuro encolhendo em volta (escala 1,3 → 1, 240 ms, mola leve) e o rótulo em branco quente embaixo. Troca **exatamente na sílaba tônica** de cada item; um tique por item. O item anterior **desliza para o lado e desbota** (não some), formando uma fileira que vira o "placar" da lista.

### 4. Ano/número que rola até a prova (N3)
**Nossa versão:** **rolo vertical de números** (como um odômetro), com desfoque de movimento vertical, em Inter Black branco quente; o número final pousa com mola (overshoot de 4%) e **acende em dourado** com um brilho pulsando uma vez. Etiqueta de vidro escuro com o valor ("R$ 50 mi") cola ao lado com pop. Som: whoosh no início do rolo, cliques acelerando e impacto suave no pouso.

### 5. "Tudo gira em volta do crescimento" → órbita (N4)
**Nossa versão:** o emblema/gráfico no centro, em dourado; uma **órbita elíptica fina** (como uma linha de vidro) inclinada em 3D (rotateX 60°); os ícones dos serviços entram na órbita um a um, no ritmo da fala, e **giram em parallax** (os da frente maiores e mais nítidos, os de trás menores e desfocados). A câmera faz push-in lento durante toda a lista. No último item, a órbita acelera por 300 ms e **para em silêncio** por 0,4 s antes da próxima frase (o nosso silêncio antes do clímax, da REF-004).
