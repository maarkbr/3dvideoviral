# SITEPRO — Kit para prospectar pelo WhatsApp Web com o Claude Code no seu computador

## 1. Instalar (uma vez, no Windows)

1. Descompacte o `SITEPRO_KIT.zip` em `C:\NearBrain\Near Brain\prospeccao` (é a pasta que você já usa).
2. Abra o PowerShell **nessa pasta** e instale a skill:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force ".\skills\prospeccao" "$env:USERPROFILE\.claude\skills\"
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\commands" | Out-Null
Copy-Item -Force ".\commands\prospeccao.md" "$env:USERPROFILE\.claude\commands\"
```

3. Deixe o WhatsApp Web aberto e logado no navegador em que a extensão Claude está conectada.
4. Inicie o Claude Code com a integração de navegador:

```powershell
claude --chrome
```

Dentro do Claude Code, o comando `/chrome` mostra se a extensão está conectada. A integração foi feita para o Chrome. Se ela não achar o Brave, faça login no WhatsApp Web no Chrome com a extensão e use o Chrome.

5. **Antes de colar o prompt, preencha os dois campos `[DANIEL PREENCHE]`** no fim dele (a oferta aprovada e os contatos que você já conhece).

---

## 2. Prompt (copie tudo do bloco abaixo e cole no Claude Code)

```
Use a skill prospeccao (está em ~/.claude/skills/prospeccao). Você é o operador comercial da SITEPRO, que faz sites, catálogos online e lojas virtuais para lojas de moda. Eu sou o Daniel, dono desta conta de WhatsApp, e estou aqui no terminal acompanhando e aprovando.

ARQUIVOS NESTA PASTA
- sitepro/SITEPRO_DOSSIES_E_ABORDAGENS.md (dossiê e primeira mensagem de cada lead)
- sitepro/SITEPRO_LEADS_NACIONAIS.csv (lista com 16 lojas)
- sitepro/crm/leads.csv (CRM, atualize a cada contato)
- Site de exemplo para mostrar quando pedirem: https://lange-modas-demo.vercel.app/

ETAPA 1 — VERIFICAÇÃO, SEM ENVIAR NADA
1. Diga quais ferramentas de navegador você tem nesta sessão e qual delas controla o meu navegador já aberto.
2. Não abra navegador anônimo ou isolado, não peça QR Code, não leia cookies, senhas ou tokens.
3. Ache a aba do WhatsApp Web, confirme que a lista de conversas aparece e abra uma conversa qualquer sem enviar nada.
4. Se não conseguir, pare e me diga exatamente o que falta. Não finja acesso.

ETAPA 2 — CONTATOS QUENTES PRIMEIRO (maior chance de venda hoje)
Para cada pessoa da lista CONTATOS QUE EU CONHEÇO lá embaixo, escreva uma mensagem curta e pessoal, me mostre e só envie depois do meu "ok". Quem já me conhece responde muito mais do que uma loja que nunca ouviu falar de mim.

ETAPA 3 — LEADS FRIOS, UM POR VEZ
Siga a ordem do dossiê, começando por N01, N02, N03 e N04, depois N05 a N12. Para cada empresa:
a) Abra o Instagram dela no navegador. Confirme que está ativa, que NÃO tem site ou loja virtual própria no link da bio, e pegue o WhatsApp comercial público. Se tiver site, se não achar o número ou se houver dúvida, pule e registre o motivo.
b) Abra a conversa no WhatsApp Web. Confira se o nome ou número é o da loja.
c) Envie as duas mensagens do dossiê, trocando a saudação conforme o horário. Assinatura sempre "Daniel, da SITEPRO".
d) Confirme visualmente que as mensagens saíram (tique). Só conte como enviado depois disso.
e) Atualize o CRM.
Ritmo: uma empresa por vez, com alguns minutos de intervalo entre uma e outra, no máximo 10 empresas novas hoje, só das 9h às 18h no horário da cidade da loja. Não use truque nenhum para parecer humano ou para burlar o WhatsApp. O que protege o número é volume baixo e mensagem pessoal.

ETAPA 4 — QUANDO ALGUÉM RESPONDER
Volte às conversas que responderam a cada 15 a 20 minutos. Para cada resposta:
- Use a skill (diagnóstico antes de oferta, uma pergunta por vez, sem pressão).
- Respostas de conversa e diagnóstico, e mandar o site de exemplo quando pedirem, você pode enviar direto. Avise que é um exemplo, não um cliente.
- Preço: só a OFERTA APROVADA lá embaixo, sem inventar outro valor. Desconto, prazo diferente, funcionalidade extra ou qualquer condição nova: me pergunte aqui antes.
- Se perguntarem se é robô ou atendimento automático, não responda. Me chame, que eu respondo.
- "Não tenho interesse" ou "não me chame" encerra. Responda "Tranquilo, obrigado pela resposta" e registre "Sem contato adicional".

ETAPA 5 — FECHAMENTO E PAGAMENTO
Só quando o cliente disser claramente que quer contratar:
1. Resuma escopo, valor e prazo (os da oferta aprovada) e peça a confirmação dele por escrito.
2. Me avise aqui no terminal. Eu confirmo e digito aqui a chave Pix e o nome do recebedor. Não guarde a chave em nenhum arquivo.
3. Mande os dados de pagamento só depois do meu ok. Nunca peça pagamento antes de o cliente confirmar a compra.
4. Venda ganha = cliente confirmou por escrito e EU confirmei que o Pix caiu na conta. Você não consegue ver minha conta, então pergunte para mim.

REGRAS DAS MENSAGENS
Curtas, naturais, sem dois-pontos e sem emoji. Uma pergunta por mensagem. Nada de "conforme", "venho por meio desta", "solução completa". Não invente cliente, portfólio, depoimento, prazo, desconto nem urgência. Natal é uma data real para lojas de moda. Só use o argumento "dá pra estar no ar antes do Natal" se o prazo da oferta aprovada permitir.

RELATÓRIO
A cada rodada, me mostre uma tabela com: empresa, checagem, enviado (sim/não, com prova visual), resposta, próximo passo. E os totais: contatos enviados, respostas, conversas em negociação, propostas, vendas confirmadas e valor recebido (só o que eu confirmei).

OFERTA APROVADA [DANIEL PREENCHE]
- O que entrega: (ex. site vitrine com catálogo de até X produtos, botão de pedido pelo WhatsApp, domínio, versão para celular)
- Preço: R$ ____ (forma de pagamento: ____)
- Prazo de entrega: ____ dias depois de receber fotos e textos
- Sinal para começar: ____%

CONTATOS QUE EU CONHEÇO [DANIEL PREENCHE]
- Nome, loja, cidade, como conheço
- ...
```

---

## 3. Sobre vender R$ 500 ainda hoje
- Venda no mesmo dia vem quase sempre de **quem já conhece você**: amigos, clientes antigos, conhecidos com loja. Preencha essa lista antes de começar.
- Na lista fria, o esperado hoje é **resposta e conversa**, não fechamento. Lojas que nunca ouviram falar da SITEPRO raramente pagam no primeiro dia. Siga as conversas nos dias seguintes.
- O Natal é um motivo real para a loja querer vender online agora. Uma oferta simples e com prazo curto, que você consiga cumprir, aumenta a chance de fechar rápido.
- Ninguém garante a venda de hoje.
