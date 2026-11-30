# Playbook — Sites para negócios locais (Operação Jarvis)

Método: achar negócio bem avaliado no Google **sem site**, montar o site pronto com os dados públicos,
mandar no WhatsApp já feito. O cliente vê o resultado antes de pagar.

## 1. Prospecção (quem abordar)

Critérios do lead ideal:
- Perfil no Google Maps **sem site** (ou com link só para Instagram/Linktree).
- Nota **≥ 4,5** e **≥ 30 avaliações** — negócio que funciona e tem orgulho disso.
- WhatsApp visível no perfil.
- Nichos que convertem bem: barbearia, salão, estética, manicure, pet shop, oficina, dentista,
  clínica, academia/estúdio, açaí/hamburgueria, chaveiro, assistência técnica.

Busca: `barbearia em <bairro>, <cidade>` no Google Maps → abrir cada perfil → anotar em `leads.csv`.

Dados que coletar (tudo público): nome, endereço, horário, WhatsApp, nota, nº de avaliações,
3 avaliações reais (texto + primeiro nome), Instagram.

## 2. Produção do site (15–20 min por lead)

1. Copiar `modelos/barbearia/` para `clientes/<nome-do-negocio>/`.
2. Preencher o bloco `CONFIG` no topo do `index.html`.
3. Avaliações: **só as reais do Google**, copiadas com o primeiro nome. Nunca inventar.
4. Fotos ilustrativas por enquanto (é o que a mensagem diz).
5. Publicar e pegar o link (GitHub Pages / Netlify / Vercel — grátis).

## 3. Roteiro de mensagens (WhatsApp)

**Msg 1 — abertura (com o link):**
> Oi, tudo certo? Aqui é o {SEU_NOME}. Vi que a {NEGÓCIO} tem nota {NOTA} no Google, mas vocês ainda
> não têm site, então tomei a liberdade de fazer um para vocês. Olha como ficou:
> {LINK}
>
> Tem até botão de WhatsApp automático para o cliente marcar horário direto com vocês.
>
> Você gostou?

**Msg 2 — quando responderem (explica o esforço):**
> Tudo bem, {NOME}, prazer!
>
> Deu um trabalho bom, viu. Pesquisei a {NEGÓCIO} no Google e montei tudo com o que é público lá:
> endereço, horário de funcionamento, o WhatsApp, a nota e as avaliações dos clientes. Depois desenhei
> a página em cima disso, pensando em quem procura {NICHO} aí na região pelo celular.
>
> As fotos ainda são ilustrativas. Se vocês gostarem, eu troco pelas fotos de vocês e coloco os
> serviços e preços de vocês.
>
> O que achou do resultado?

**Msg 3 — "foi de graça?" / "quanto é?" (preço + valor):**
> A demonstração eu fiz de graça sim, {NOME}, por minha conta. Preferi mostrar pronto do que ficar só falando.
>
> E você não precisa "usar" o site, quem usa é o cliente. O cara procura {NICHO} no Google, cai na
> página, vê a nota {NOTA}, o endereço, o horário e já chama vocês no WhatsApp para marcar.
> Também serve de link na bio do Instagram.
>
> Se quiser ficar com ele, são R$ 297, pagamento único, já com domínio e hospedagem. Eu coloco as
> fotos, os serviços e os preços do jeito que vocês quiserem.
>
> Quer que eu ajuste com as fotos de vocês para ver como fica?

**Msg 4 — "e a manutenção? como adiciono coisas?":**
> Valeu demais, {NOME}, fico feliz de ouvir isso!
>
> Manutenção você não precisa se preocupar, fica tudo comigo: o site fica no ar e eu cuido da parte técnica.
>
> E quando quiser mudar ou adicionar alguma coisa, tipo preço, serviço novo, foto ou horário, é só me
> mandar aqui no WhatsApp que eu faço a alteração para você. Não precisa mexer em nada.
>
> Quer me mandar umas fotos e a lista de serviços com os preços? Aí eu já deixo tudo pronto para vocês.

**Msg 5 — pagamento:**
> Fica assim: você me manda as fotos e os preços, eu deixo o site final no ar com o domínio
> {dominio}.com.br e te mando para aprovar. Aprovou, você faz o Pix de R$ 297 (chave: {PIX}) e é seu.

**Follow-up (sem resposta em 48h), uma vez só:**
> Oi {NOME}, conseguiu dar uma olhada no site da {NEGÓCIO}? Se não curtir, sem problema, só me fala que eu tiro do ar.

## 4. Objeções rápidas

| Objeção | Resposta |
|---|---|
| "Já tenho Instagram" | "Perfeito, o site não substitui, ele soma: quem procura no Google não acha o Instagram. E o site vira o link da bio." |
| "Tá caro" | "É pagamento único, menos que 10 cortes. Se vier 1 cliente novo por semana pelo Google, paga no primeiro mês." |
| "Vou pensar" | "Claro! Quer que eu já coloque as fotos de vocês para você decidir vendo pronto?" |
| "Não tenho interesse" | "Tranquilo, obrigado pela atenção! Vou tirar a página do ar." (e tira) |

## 5. Regras da operação (proteger o número e a reputação)

- **Envio manual, 1 a 1, personalizado.** Nada de disparo em massa: o WhatsApp bane números
  que mandam muita mensagem para quem não tem o contato salvo.
- Use um **WhatsApp Business** separado. Comece com 10–15 abordagens/dia e suba aos poucos.
- Horário comercial (9h–18h), nunca domingo.
- Se pedirem para não mandar mais, respeita e tira o site do ar.
- Avaliações e nota no site: só dados reais.

## 6. Metas e números

Conversão realista para esse método: 5% a 15% das abordagens viram venda
(os prints mostram o melhor caso, não a média). Com 15 abordagens/dia, 5 dias/semana:
~75 abordagens → ~4 a 11 vendas/semana → R$ 1.200 a R$ 3.200/semana.

Upsell depois da venda: manutenção mensal (R$ 29–49), Google Meu Negócio otimizado, posts.
