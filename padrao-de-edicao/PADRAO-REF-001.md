# PADRÃO DE EDIÇÃO — REFERÊNCIA 001

Extraído de [REF-001-analise.md](REF-001-analise.md). É uma **caixa de ferramentas**, não um molde: cada vídeo usa só o que serve à fala dele.
Adaptado ao nosso trabalho principal: **cortes verticais 9:16 (TikTok, Shorts, Reels)** de criadores de finanças, negócios e mentalidade, com notas para 16:9 quando muda algo.

---

## 1. Princípios visuais

1. **A imagem diz o que a fala diz, no mesmo instante.** Todo elemento entra na palavra falada (tempo do whisper), nunca "mais ou menos ali".
2. **Cada elemento tem uma função:** anunciar, provar, organizar ou destacar. Se não faz nenhuma das quatro, sai.
3. **Primeiro o recipiente, depois o conteúdo.** Caixa → texto, com 100–250 ms entre os dois.
4. **Modos de tela com papel definido:**
   - **Rosto** quando a pessoa opina, promete, provoca ou pede algo.
   - **Rosto + gráfico** quando há um número, nome, lista ou conceito para fixar.
   - **Palco** (gráfico grande + rosto pequeno) quando uma explicação precisa de diagrama. No vertical, o gráfico fica em cima e o rosto embaixo.
5. **Profundidade de verdade:** vidro fosco sobre o vídeo, texto atrás da pessoa e cartões em perspectiva. Use no máximo 1 truque de profundidade por corte curto.
6. **Contraste de modo:** fundo do gráfico escuro e o vídeo natural. A troca de modo deve ser perceptível sem texto.

## 2. Técnicas de edição

| Técnica | Regra |
|---|---|
| Corte de pausa | Deixar **60–120 ms** entre frases. Respiros fora. Nunca cortar no meio de uma palavra nem apagar uma ressalva que muda o sentido |
| Punch-in | A cada emenda no rosto, alternar escala **1,00 ↔ 1,15–1,20** e deslocar o centro 2–4%. Nunca dois cortes seguidos na mesma escala |
| Troca de modo | Na primeira palavra de uma frase-chave, nunca no meio de uma ideia |
| Ritmo de estímulo | Algo muda a cada **2–4 s** em corte curto (a cada 2–6 s em vídeo longo): emenda, pílula, número, ícone ou zoom |
| Capítulos | Só em vídeo de mais de 3 min. Em corte curto, a "virada" é uma frase em destaque, não um cartão |

## 3. Motion design: biblioteca de componentes

Todos feitos em HyperFrames, reutilizáveis:

| Componente | Descrição | Tempo |
|---|---|---|
| **Pílula** | Fundo #111821 a 85%, borda 1 px ciano, brilho externo suave, 1–4 palavras com a palavra-chave em ciano | Entra em 220 ms (escala 0,92→1 + opacidade), fica enquanto a ideia vale, sai em 180 ms com blur |
| **Lower third / selo** | Rótulo pequeno em versalete ("PASSO A PASSO", "DADO", "FONTE") + título curto com 1 palavra em ciano | Caixa em 250 ms, texto +150 ms |
| **Cartão de número** | Número grande contando até o valor (ex.: "R$ 1,2 mi", "12% a.a."), legenda curta embaixo | Contagem 600–900 ms, com desaceleração no fim |
| **Checklist de vidro** | Vidro fosco (blur 20 px, borda branca a 15%), itens que ganham check no momento falado, item atual com spinner, pendentes a 40% | Cada check: pop de 150 ms |
| **Ícone-metáfora** | Um ícone fixo por conceito (ex.: cofre = reserva, gráfico = juros compostos). Repetir o mesmo ícone sempre que o conceito volta | 250 ms com mola leve |
| **Sublinhado/marcador** | Traço ciano que cresce do centro (ou da esquerda) sob a palavra-chave | 300 ms |
| **Texto atrás da pessoa** | Palavra gigante atrás da cabeça. **No máximo 1 por corte**, na frase mais forte | 300 ms de entrada, fica 1,5–2,5 s |
| **Transição de modo** | Zoom curto no rosto + rosto encolhendo para o quadrinho + entrada do gráfico, com blur de movimento em 2–3 quadros | 350–450 ms |
| **Saída padrão** | Blur 0→12 px + opacidade | 200–300 ms |

**Proibido:** transições de pacote (cubo, página virando, glitch gratuito), giros longos, elementos que pulsam sem motivo, mais de 2 elementos entrando juntos.

## 4. Tipografia

- Uma família sem serifa geométrica em negrito (Inter ou similar, com licença livre) para títulos, pílulas e legendas.
- **Destaque em 1–2 palavras por frase**, só por cor (ciano). Nunca destaque por fonte diferente.
- Hierarquia: título 1× → pílula 0,55× → rótulo em versalete 0,3× (com espaçamento maior).
- Números financeiros sempre formatados do jeito brasileiro: "R$ 1.250,00", "12,5%", "R$ 3 mi".

## 5. Legendas (o que a REF-001 não tem e nós precisamos)

A referência não usa legenda corrida. Para cortes verticais ela é **obrigatória**. Regras derivadas do mesmo estilo:
- 1 a 3 palavras por vez, de palavra em palavra, sincronizadas pelo tempo do whisper e **revisadas à mão** (nomes, números, termos financeiros).
- Branco com contorno ou sombra suave. A palavra falada no momento ou a palavra-chave em **ciano**. Escala 1,0→1,06 só na palavra-chave.
- Posição: terço inferior, **acima da faixa da interface** do TikTok/Reels (fora dos ~20% de baixo e dos ~12% da direita).
- Quando um gráfico ocupa o terço inferior, a legenda sobe ou some. Nunca sobrepor.
- Glossário de correção obrigatória (a REF-001 mostrou que o whisper erra): Claude, Codex, FFmpeg, prompt, Selic, CDI, IPCA, Tesouro Direto, FII, ETF, dividend yield, nomes próprios.

## 6. Som

- **A voz manda.** Loudness final **−14 LUFS**, pico real ≤ −1 dBTP, compressão leve para estabilizar.
- **Trilha:** opcional. A REF-001 não usa nenhuma. Quando usar, fica de −24 a −30 dB abaixo da voz e abaixa sozinha quando há fala (sidechain). Nunca trilha com letra.
- **Efeitos sonoros só nas viradas:** whoosh curto na transição de modo ou capítulo, "pop" discreto em número grande. Nada em todo elemento.
- Nunca alterar timbre, tom nem velocidade da voz original.

## 7. Ritmo e estrutura

**Corte curto (30–75 s):**
1. **0–2 s, gancho:** a frase mais forte do trecho, com um elemento visual que prova ou provoca. Sem logo nem vinheta.
2. **2–8 s, contexto mínimo:** quem fala ou do que se trata (selo com o nome do criador e a fonte).
3. **Desenvolvimento:** uma ideia por bloco, um elemento visual por ideia.
4. **Fechamento:** a conclusão da própria pessoa, sem cortar o raciocínio. Termina na fala, sem tela final longa.

**Vídeo longo:** gancho → agenda visível → recompensa prometida → capítulos → entrega da recompensa → chamada para comentar → despedida curta.

## 8. Retenção (só o que serve à narrativa)

- Lacuna logo de cara ("poucos te mostram como…").
- Agenda ou contador quando há lista ("3 erros", "2 de 3").
- Recompensa prometida **e entregue** de verdade.
- Mudança de estímulo a cada 2–4 s.
- Objeção respondida na hora em que surge (a pílula com a resposta).

## 9. Qualidade (checagem antes de entregar)

- [ ] Nenhuma tela parada ou vazia por mais de 1 s enquanto alguém fala
- [ ] Todo texto legível no celular (altura mínima ~42 px em 1080×1920)
- [ ] Prints e gravações de tela com zoom no trecho citado
- [ ] Legenda revisada contra o glossário, números conferidos
- [ ] Rosto nunca cortado no reenquadramento. Olhos no terço superior
- [ ] −14 LUFS, sem estouro, voz sempre acima de qualquer trilha ou efeito
- [ ] Sentido da fala preservado: nenhum corte muda o que a pessoa quis dizer
- [ ] Crédito ao criador original visível

## 10. Erros a evitar (vistos na REF-001 ou que ela evitou bem)

- Cartão vazio enquanto a pessoa fala (REF-001, 2:15).
- Minutos de gravação de tela sem zoom (REF-001, 3:00–3:58).
- Prints com texto ilegível.
- Transcrição sem revisão de nomes.
- Áudio abaixo de −16 LUFS para celular.
- ✅ Bons exemplos a manter: entrada em camadas, sincronia com a palavra, paleta curta com função, fim curto, promessa cumprida.

---

### Tokens de cor (ponto de partida, ajustável por canal)

| Nome | Valor | Uso |
|---|---|---|
| `--fundo-grafico` | #05070B → #0B222F (degradê com brilho ciano no canto) | Cartões e capítulos |
| `--pilula` | #131823 | Fundo de pílulas |
| `--ciano` | #00C1EC | Destaque, bordas, sublinhado |
| `--borda-suave` | #5A8FB1 | Contorno das pílulas |
| `--branco` | #FFFFFF | Texto principal |
| `--verde-ok` | #22C55E | Só para check e acerto |
| `--vermelho-alerta` | #EF4444 | Só para erro, perda ou corte |
| `--palco-claro` | #F1F5F9 com grade de 1 px | Fundo do modo palco (vídeo longo) |
