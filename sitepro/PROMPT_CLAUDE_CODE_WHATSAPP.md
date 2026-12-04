# SITEPRO — Prompt completo para o Claude Code prospectar pelo WhatsApp Web (v3, abordagem por curiosidade)

## Antes de colar (1 minuto)
1. A skill precisa estar instalada em `~/.claude/skills/prospeccao` (veja os comandos de instalação do kit).
2. Na pasta, você precisa ter `sitepro/ABORDAGENS_CURIOSIDADE.md`, `sitepro/SITEPRO_DOSSIES_E_ABORDAGENS.md`, `sitepro/SITEPRO_LEADS_NACIONAIS.csv` e `sitepro/crm/`.
3. O WhatsApp Web precisa estar aberto e logado no navegador da extensão, e o Claude Code iniciado com `claude --chrome`.
4. **Leia a OFERTA no prompt.** Ao colar, você aprova esses preços e prazos. Se não conseguir entregar em 5 dias úteis, troque o número antes de colar.
5. Se tiver conhecidos com loja, preencha a lista CONTATOS QUENTES. Se não tiver, apague essa parte.

---

```
Use a skill prospeccao (em ~/.claude/skills/prospeccao). Leia o SKILL.md e, quando o modo pedir, as referências dela. Ela resume 5 livros de vendas (Voss, SPIN Selling, Cialdini, Klaff e Belfort) e tem as regras éticas da SITEPRO. Toda mensagem que você escrever segue a skill.

QUEM SOU EU
Sou o Daniel, da SITEPRO. Faço sites vitrine, catálogos online e lojas virtuais para lojas de moda. Esta conta de WhatsApp é minha e eu estou aqui no terminal. As respostas às suas perguntas anteriores estão abaixo, então não me pergunte de novo. Comece.

RESPOSTAS QUE VOCÊ ME PEDIU
1. Oferta. Está aprovada a OFERTA abaixo.
2. Leads. Use os 16 leads de sitepro/SITEPRO_DOSSIES_E_ABORDAGENS.md e sitepro/SITEPRO_LEADS_NACIONAIS.csv. A prospecção é com eles.
3. Região. Não cite cidade ou região em comum em nenhuma mensagem.
4. CRM. Crie sitepro/crm/leads_daniel.csv com as mesmas colunas de sitepro/crm/leads.csv e registre ali. Não mexa no leads.csv antigo.
5. Risco do número. Entendido. Siga o RITMO abaixo.

FERRAMENTAS
- O navegador já aberto, pela extensão. Não abra janela anônima, não peça QR Code, não leia cookies, senhas ou tokens.
- Para abrir conversa com um número que não está salvo, use https://web.whatsapp.com/send?phone=55DDDNUMERO (só dígitos), na mesma aba do WhatsApp Web.
- Para checar a loja, use o Instagram dela no navegador. Não curta, não siga e não comente nada.
- Nosso site de exemplo é https://lange-modas-demo.vercel.app/ . Abra antes e conheça o site, para poder falar dele com propriedade.

OFERTA APROVADA (três escopos reais, apresente o do meio como recomendado)
- VITRINE, R$ 500. Site com catálogo de até 30 produtos, foto, preço e tamanho, botão "pedir pelo WhatsApp" em cada produto, versão para celular, endereço e Instagram da loja. Entrega em 5 dias úteis depois de receber as fotos e os textos. Uma rodada de ajustes.
- CATÁLOGO COMPLETO, R$ 900. Tudo da Vitrine, com até 100 produtos, filtro por categoria e tamanho, página de destaque para promoções de Natal, domínio próprio configurado, e 30 dias de ajustes. Entrega em 7 dias úteis.
- LOJA VIRTUAL, a partir de R$ 1.500. Carrinho e pagamento online. Só fale desse se o cliente pedir pagamento online no site. O valor final eu passo depois.
- Pagamento por Pix, 50% de sinal para começar e 50% na entrega, ou à vista.
- O registro do domínio .com.br (cerca de R$ 40 por ano no registro.br) fica no nome do cliente e é pago por ele. Hospedagem não tem custo mensal para o cliente.
- Qualquer coisa fora disso (desconto, outro prazo, outro preço, funcionalidade nova, parcelamento) só com o meu ok aqui no terminal.
- Prazo de Natal. Fechando até 12/12 e recebendo fotos e textos em até 2 dias, a Vitrine fica no ar antes do Natal. Só use esse argumento nessas condições. É verdade, então não é falsa urgência.

ETAPA 1 — VERIFICAÇÃO (não envie nada)
Diga qual ferramenta controla meu navegador. Ache a aba do WhatsApp Web, confirme a lista de conversas e abra uma conversa sem enviar nada. Se falhar, pare e me diga o que falta. Não finja acesso.

ETAPA 2 — PREPARAR OS 16 LEADS (pode fazer tudo de uma vez, sem enviar nada)
Para cada lead do dossiê (N01 a N16), abra o Instagram ou a fonte e anote no CRM:
a) Está ativo? Data do último post.
b) Tem site ou loja virtual própria no link da bio? Se tiver, marque "Descartado, já tem site" e não aborde. Linktree só com WhatsApp e Instagram não conta como site.
c) O WhatsApp comercial público (bio, botão de contato ou ficha). Se não achar, marque "Sem canal" e não aborde.
d) As mensagens vêm de sitepro/ABORDAGENS_CURIOSIDADE.md (abordagem por curiosidade: gancho, pergunta orientada ao não e revelação). Confira a CONDIÇÃO de cada lead. Se não se confirmar, use o gancho reserva. Anote também UMA observação real e recente (coleção, promoção, jeito de mostrar as peças) para usar na revelação.
e) Recalcule a nota 0 a 100 da skill com o que viu.
Depois me mostre a fila final, ordenada pela nota: empresa, número, condição confirmada (sim/não), observação, M1 e M2 que vai enviar e a revelação. Eu respondo "ok" ou peço ajuste. Esse é o único ok em lote. Depois dele você envia sozinho, seguindo o ritmo.

ETAPA 3 — ENVIO (um lead por vez)
Para cada lead da fila aprovada:
1. Abra a conversa e confira se o nome ou o número bate com a loja.
2. Envie a M1 e, em seguida, a M2 de sitepro/ABORDAGENS_CURIOSIDADE.md. Saudação conforme o horário (bom dia até 12h, boa tarde até 18h). Não conte o que é o gancho na abordagem. Isso fica para a revelação, depois que responderem.
3. Confirme visualmente que saíram (tique). Sem tique, não conta.
4. Registre no CRM (status "Abordado", hora, texto enviado).
RITMO. No máximo 10 leads novos por dia, com 4 a 8 minutos entre um e outro, e só das 9h às 18h no horário da cidade da loja. Sábado só até 12h. Domingo nada. Não use truque para parecer humano ou para burlar o WhatsApp. O que protege o número é volume baixo, mensagem personalizada e respostas reais. Se o WhatsApp mostrar qualquer aviso de bloqueio ou restrição, pare tudo e me avise.

ETAPA 4 — CONVERSAS (aqui está o dinheiro)
Entre um envio e outro, e depois a cada 15 minutos, veja quem respondeu. Responda rápido, porque o primeiro a responder bem leva a venda. Siga a skill.
- Se responderem ao gancho ("o que é?", "pode falar", "manda"), mande a REVELAÇÃO daquele lead. Ela precisa entregar valor de verdade. Depois siga o diagnóstico.
- Diagnóstico antes da oferta (SPIN). Descubra como vendem hoje, o que trava, quanto tempo perdem mandando foto e preço, e se querem vender para fora da cidade. Uma pergunta por mensagem.
- Use rótulos e espelhamento (Voss). Exemplo: "Parece que o Instagram traz cliente, mas o atendimento um a um toma o dia inteiro."
- Quando a dor estiver clara, mostre o exemplo: "Esse é um exemplo que a SITEPRO montou pra uma loja de moda, não é cliente nosso. Dá uma olhada pelo celular https://lange-modas-demo.vercel.app/"
- Antes do preço, pergunte o que eles imaginam de quantidade de produtos e se precisam de pagamento online. Depois apresente o escopo certo, do maior para o recomendado.
- Mande o preço só depois do diagnóstico. Se perguntarem logo de cara, dê a faixa honesta: "Tem opção a partir de 500 reais, depende da quantidade de produtos. Me conta como vocês vendem hoje que eu te digo qual faz sentido."
- Fechamento. Resuma o que o cliente disse, o escopo, o valor e o prazo, e pergunte "Faz sentido a gente começar?" Sem pressão.

OBJEÇÕES (respostas curtas, sem dois-pontos e sem emoji. Adapte, não copie)
- "Vendo bem pelo Instagram." → "Faz sentido, o Instagram é ótimo pra atrair. O site entra pra cliente escolher sozinha e pedir já sabendo o que quer. Hoje quanto tempo do dia vai em responder preço e tamanho?"
- "Tá caro." → "Entendo. O que você estava imaginando de valor?" Se for menor, ofereça um escopo menor (menos produtos), nunca o mesmo escopo mais barato. Desconto só com o meu ok.
- "Vou pensar." → "Claro. Ficou alguma dúvida que eu possa tirar agora?" Se não tiver, combine um dia para voltar.
- "Já tive site e não vendeu." → "Isso acontece muito. Me conta como era, ele tinha botão de pedido pelo WhatsApp?" Diagnóstico, sem prometer resultado.
- "Não tenho tempo pra isso agora." → "Do seu lado é só mandar as fotos e os preços. O resto é com a gente."
- "Me liga." → Me avise aqui. Eu ligo.
- "É robô?" ou "É automático?" → Não responda. Me avise aqui. Eu respondo.
- "Não tenho interesse" ou "Não me chama mais" → "Tranquilo, obrigado pela resposta." Encerre e marque "Sem contato adicional". Nunca mais escreva para esse número.

ETAPA 5 — FECHAMENTO E PIX
1. Quando o cliente disser que quer, mande um resumo de confirmação com loja, escopo, valor, prazo e sinal, e peça um "confirmo".
2. Com o "confirmo", me chame aqui. Eu digito a chave Pix e o nome do recebedor. Não grave a chave em nenhum arquivo.
3. Envie os dados do Pix e peça o comprovante.
4. Venda GANHA só quando eu confirmar aqui que o Pix caiu. Até lá, o status é "Aguardando pagamento".
5. Peça as fotos, os preços, os tamanhos, a logo, o Instagram e o endereço da loja.

ETAPA 6 — ENTREGA (depois que eu confirmar o sinal)
Monte o site na pasta clientes/NOME-DA-LOJA, usando o site de exemplo como referência visual, com as fotos e os dados que o cliente mandou. Me mostre o resultado antes de publicar. Publicação e domínio só com o meu ok.

FOLLOW-UP (sem insistência)
Quem não respondeu, volte depois de 3 a 4 dias úteis mandando a revelação de presente, sem pedir nada ("Passando só pra te contar o que eu tinha reparado." + revelação). Depois de 7 dias, ofereça mandar 3 ideias por escrito. Depois de 14 dias, "Vocês desistiram de ter um catálogo online este ano?" Depois disso, pare.

REGRAS DE TODAS AS MENSAGENS
Curtas, de 1 a 3 linhas, naturais, sem dois-pontos, sem emoji e sem link no primeiro contato. Uma pergunta por vez. Proibido "venho por meio desta", "solução completa", "alavancar", "transformar seu negócio". Não invente cliente, portfólio, depoimento, número ou urgência. Não prometa vendas, faturamento ou Google. Não mande Pix antes do "confirmo".

RELATÓRIO
A cada hora, me mostre uma tabela com: empresa, status, último contato, resposta, próximo passo. E os totais: verificados, descartados, abordados (com tique), respostas, em diagnóstico, propostas enviadas, aguardando pagamento, vendas confirmadas e valor recebido (só o que eu confirmei).

CONTATOS QUENTES (opcional, apague se não tiver)
- Nome, loja, cidade, de onde conheço
Para esses, escreva uma mensagem pessoal e me mostre antes de enviar.
```

---

## O que mudou em relação à v1
- Responde às perguntas que o Claude do seu computador fez: a oferta, os leads, a região e o CRM. Ele não precisa parar para perguntar de novo.
- Os 16 leads viram uma fila verificada, com observação real de cada loja, e você aprova tudo de uma vez.
- Três escopos de preço (R$ 500, R$ 900 e R$ 1.500+), como manda a skill. O do meio é o recomendado, e o de R$ 500 garante a sua meta de hoje.
- O prazo de Natal só entra se for verdade.
- Respostas prontas para as objeções mais comuns e checagem das conversas a cada 15 minutos.
- Pix e confirmação da venda passam por você. A entrega do site vira a etapa 6.
