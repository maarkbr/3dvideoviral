# Padrão de Landing Pages de Elite — Operação Jarvis

Aplica-se a **dois tipos de página**:
- **(A) Demos e sites de clientes** (barbearias, clínicas, etc.): objetivo = visitante chama no WhatsApp / agenda.
- **(B) Nossa própria página de vendas** (vender sites para empresas): objetivo = dono de negócio pede uma demo.

> **Regra-mãe:** persuasão máxima com **verdade total**. Toda promessa, número, depoimento, garantia ou urgência precisa ser real e verificável. Em (A), só dados públicos da empresa ou fornecidos por ela. Em (B), só resultados reais da nossa operação. Se não existe o dado, a seção usa outra forma de convencer — nunca um número inventado.

---

## 1. Dobra principal (os primeiros 5 segundos)

| Elemento | Padrão | (A) Cliente local | (B) Nossa página |
|---|---|---|---|
| **Headline** | O que é, para quem, qual resultado — legível em 3 s | Benefício real do negócio: "Corte de respeito no Urbis V — agende em 1 minuto pelo WhatsApp" | "Sua empresa já tem reputação no Google. Agora ela precisa de um endereço próprio." |
| **Subheadline** | Como funciona + quebra 1ª objeção | Diferencial verificado (das avaliações/bio) + "sem fila, sem ligação" | "Montamos a prévia do seu site antes de você pagar qualquer coisa." |
| **CTA** | Cor de destaque, texto de benefício (nunca "Enviar"/"Saiba mais") | "Agendar meu horário no WhatsApp" | "Quero ver a prévia do meu site" |
| **Visual de apoio** | Produto/resultado real em ação | Foto real da empresa **com autorização**; na demo, foto ilustrativa marcada como tal | Mockups de celular com demos reais que fizemos |
| **Micro-prova** | Logo abaixo do CTA | ⭐ nota e nº de avaliações **reais do Google** ("5,0 · 72 avaliações no Google") | Só números reais da operação (ex.: "X sites entregues") — se ainda não há, use a garantia de prévia grátis |

❌ Proibido em ambos: "aumente 40% em 30 dias", "usado por 1.200 empresas" ou qualquer número sem fonte.

## 2. Dor e agitação
- 3–4 situações reais do público. (A) Do ponto de vista do **cliente final** ("procurou barbearia no celular e não achou preço nem horário"). (B) Do dono ("cliente pergunta preço no direct o dia todo"; "quem pesquisa seu nome acha a concorrente/homônima de outra cidade" — usar quando houver evidência).
- Custo da inação: honesto e plausível, sem números inventados.

## 3. Solução em benefícios + 3 passos
- Traduzir recurso em ganho: "Botão de WhatsApp" → "o cliente marca sem precisar ligar".
- 3 passos. (A) "Escolha o serviço → Toque no WhatsApp → Confirme o horário". (B) "Vemos sua empresa no Google → Montamos a prévia grátis → Você aprova e o site vai ao ar".

## 4. Prova social irrefutável (só real)
- (A) Avaliações reais do Google: primeiro nome + "via Google", trechos específicos, preferir as que respondem objeções (pontualidade, preço justo, atendimento infantil).
- (B) Depoimentos e prints **de clientes nossos, com autorização**. Estudos de caso com números só depois de medidos (ex.: cliques no botão de WhatsApp via contador).
- Nunca editar, inventar ou "melhorar" depoimentos.

## 5. Objeções, garantia e FAQ
- FAQ responde as desculpas reais. (A) "Atende criança?", "Precisa agendar?", "Aceita cartão/Pix?" — só com resposta confirmada. (B) "Preciso saber mexer?", "E se eu quiser mudar algo?", "Já tenho Instagram".
- **Garantia:** só a que **o senhor aprovar e puder cumprir** (ex.: "você só paga se aprovar o site"). Devolução em dinheiro ou bônus financeiro só com decisão expressa do senhor.

## 6. Urgência, escassez e ancoragem
- **Somente reais.** (B) "Atendemos N empresas por mês para garantir qualidade" só se for verdade; prazo de condição só se existir de fato.
- Ancoragem: listar o que está incluso (domínio, hospedagem, ajustes, suporte) — valores de referência só se forem preços de mercado verificáveis.
- (A) Para negócio local, urgência normalmente não se aplica; não inventar ("últimas vagas hoje").
- ❌ Contadores regressivos falsos, "promoção acaba hoje" que não acaba.

## 7. Arquitetura técnica e UX
- **Zero fuga (B):** sem menu superior nem links que tirem da página; único caminho = CTA.
  **(A):** pode ter âncoras internas curtas (Serviços · Avaliações · Local) e mapa; links externos só WhatsApp/agendamento (AppBarber etc.) e, no rodapé, Instagram.
- **Velocidade:** carregamento < 2 s em 4G; Lighthouse ≥ 90 nas 4 categorias; imagens WebP/AVIF com `width/height`, `loading="lazy"` abaixo da dobra; fontes com `display=swap` e no máx. 2 famílias; zero JS desnecessário.
- **Mobile-first real:** testar em 360 px; botões ≥ 48 px de altura e alcançáveis com o polegar; CTA fixo no rodapé do celular; parágrafos ≤ 3 linhas.
- **Formulário sem atrito:** no máx. Nome + WhatsApp. Em (A), preferir o link direto `wa.me` em vez de formulário. Todo formulário precisa ter destino real e aviso de privacidade (LGPD).

## 8. Hierarquia visual (Z e F)
- **Hero em Z:** logo (topo esquerdo) → micro-prova/selo (topo direito) → headline + sub (centro) → CTA.
- **Conteúdo em F:** títulos à esquerda, blocos curtos, palavras-chave no início das linhas.
- **Escala tipográfica:** H1 = 2,5–3,5× o corpo (ex.: 56 px / 16 px no desktop; 36–40 px / 16 px no celular com `clamp()`).

## 9. Cores 60-30-10
- 60% fundo (off-white `#F8FAFC` ou dark `#09090B`/`#0F172A`), 30% estrutura (cards, bordas `1px solid rgba(255,255,255,.1)`), **10% cor de ação exclusiva dos CTAs** e palavras críticas.
- Em (A), a paleta parte da identidade real da empresa; a cor de ação é a que mais contrasta com ela (ex.: Space preto/prata → CTA verde-WhatsApp ou dourado vibrante). Contraste mínimo WCAG AA.

## 10. Espaço e Bento Grid
- Seções com 80–120 px de respiro no desktop (48–64 px no celular).
- Benefícios/diferenciais em **bento grid** (cards assimétricos, raio único 12 ou 16 px, ícones do mesmo traço).

## 11. Tipografia
- Inter, Plus Jakarta Sans, Geist, Satoshi ou DM Sans (corpo); display com personalidade só no título quando a marca pedir (ex.: serifada clássica da Space).
- Títulos 600–700 com `letter-spacing: -0.02em`; corpo 400 com `line-height: 1.5–1.6`. Nada de Light/Thin.

## 12. Elementos visuais
- Mockups e capturas reais > fotos genéricas. Em demos, foto de banco **só** como "ilustrativa", trocada pelas reais após o cliente enviar.
- **Direção de olhar:** pessoa na foto olhando para a headline ou o CTA.
- Tabela de preços (B): plano-alvo com borda iluminada, fundo elevado e selo "Mais escolhido" — selo só se for de fato o mais escolhido.

## 13. Micro-interações e acabamento
- Hover/active nos botões (elevação leve, brilho ou seta deslizando), `transition` 150–250 ms, respeitar `prefers-reduced-motion`.
- Glow/degradê sutil atrás do título ou mockup, em CSS (sem imagem pesada).
- Consistência: mesmo raio, mesmo traço de ícone, mesmo espaçamento base (múltiplos de 8 px).

---

## Checklist de entrega (toda página)
- [ ] Headline responde "o quê / para quem / resultado" em 3 s
- [ ] Um único objetivo de conversão; CTA com texto de benefício na dobra, no meio e no fim
- [ ] Micro-prova real logo abaixo do CTA
- [ ] Dor → solução → 3 passos → prova → FAQ → CTA final
- [ ] **Nenhum número, depoimento, garantia ou urgência sem fonte/aprovação**
- [ ] 60-30-10 respeitado; contraste AA
- [ ] H1 2,5–3,5× o corpo; parágrafos ≤ 3 linhas
- [ ] 360 px sem rolagem horizontal; botões ≥ 48 px; CTA fixo no celular
- [ ] Lighthouse ≥ 90 (performance, acessibilidade, boas práticas, SEO); LCP < 2 s
- [ ] Demo: faixa "Demonstração não oficial" + `noindex`; fotos ilustrativas marcadas
- [ ] Capturas celular/desktop salvas em `relatorios/capturas/`
