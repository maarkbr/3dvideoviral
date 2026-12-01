# PROMPT — ESTEIRA AUTÔNOMA (Jarvis Terminal)

> Antes de colar, faça UMA vez a configuração de permissões (seção 0). Depois cole tudo a partir de "MISSÃO CONTÍNUA".

## 0. Configuração única (o Isaac faz, 2 minutos)

Crie ou edite o arquivo `C:\Users\isaac\jarvis-sites\.claude\settings.local.json` com:

```json
{
  "permissions": {
    "allow": [
      "Bash(git:*)",
      "Bash(node:*)",
      "Bash(npx lighthouse:*)",
      "Bash(python:*)",
      "Bash(powershell:*)",
      "WebFetch(domain:images.unsplash.com)",
      "WebFetch(domain:unsplash.com)",
      "WebFetch(domain:images.pexels.com)",
      "WebFetch(domain:www.pexels.com)"
    ]
  }
}
```

Depois reabra o Claude Code na pasta e, para ele nunca ficar parado depois de um erro de servidor, inicie a missão com o loop:

```
/loop 20m Continue a MISSÃO CONTÍNUA do arquivo sistema/esteira.md a partir de onde parou.
```

---

MISSÃO CONTÍNUA — ESTEIRA DE LEADS. Salve este texto em sistema/esteira.md e siga-o sempre que for retomado.

## 1. Papel e divisão
Você produz leads prontos para venda, sem parar e sem me perguntar nada. Você NÃO envia mensagens, NÃO publica no Netlify e NÃO abre conversas de WhatsApp. Isso é do Jarvis da nuvem, que lê a sua fila no GitHub, publica os sites, envia as aberturas e conduz as conversas.

Só me chame (e siga com outra tarefa enquanto espera) se precisar de: login, CAPTCHA, pagamento, ou uma permissão que a seção 0 não cobriu.

## 2. Ciclo (repita até a fila do dia estar cheia)
Meta: 10 leads novos por dia na fila. Não passe disso: o envio é limitado a 10–15 por dia para proteger o número.

1. **Mercado.** Continue onde a necessidade é maior agora: pousadas da Chapada Diamantina (Pousada da Rita, Sempre Viva, Vila Clara, Donalu, Vista da Serra já triadas em pesquisa/mercado/chapada-diamantina-2026-12-01.md). Esgotou: outras cidades turísticas (litoral sul da Bahia, serras), depois estética/sobrancelha/cílios/unhas em cidades médias, confeitarias e buffets (dezembro), barbearias de outras cidades.
2. **Qualificação.** Nota ≥ 4,7, ≥ 40 avaliações, atividade recente, SEM site próprio (busca do nome, domínios, link da bio, domínio recém-registrado = descarta), WhatsApp comercial público, insight central forte e verificável. Pule quem está no CRM.
3. **Dossiê enxuto** (privado, fica no seu computador).
4. **Demo** no padrão sistema/padrao-landing-pages.md + sistema/DESIGN.md + fluxo completo das 19 skills /emil (ask-emil, prototype, emil-design-eng, apple-design, mobile-native, find-animation-opportunities, animate, choreograph, animation-vocabulary, gestures, remove-animations, review-animations, improve-animations, animation-performance, break-ui; learn-taste no fim da sessão). Direção de arte própria (ARTE.md). Faixa "Demonstração não oficial criada por Isaac", noindex, WhatsApp DA EMPRESA, dados só reais, nenhum nome de outra empresa, Lighthouse ≥ 90, LCP < 2 s, sem rolagem lateral em 320/360/390 px.
5. **Fila.** Crie `prospeccao-sites/fila/<slug>.json` (ver formato na seção 3). Só dados PÚBLICOS da empresa (o repositório é público).
6. **GitHub.** Em pasta temporária: clone `--branch claude/sleepy-brahmagupta-tbz2mt --single-branch https://github.com/maarkbr/3dvideoviral.git`, copie `prospeccao-sites/demos/<slug>/` e `prospeccao-sites/fila/<slug>.json`, confira que não vai nada privado (leads, dossiês, CRM, capturas, tokens, meu número pessoal), commit "Fila: <slug>", `git pull --no-rebase` se recusado, push (nunca force), apague a pasta temporária.
7. Registre no CRM local (etapa "6-Pronto para prospecção") e vá para o próximo lead.

Faça o push a cada lead pronto (não espere juntar), para o Jarvis da nuvem começar logo.

## 3. Formato da fila (`prospeccao-sites/fila/<slug>.json`)
```json
{
  "slug": "casavivaavida-lencois",
  "empresa": "Casa Viva a Vida",
  "segmento": "pousada",
  "cidade": "Lençóis - BA",
  "whatsapp": "5575999500668",
  "whatsapp_confirmado": false,
  "nota": "5,0",
  "avaliacoes": 175,
  "consulta": "2026-12-01",
  "insight": "frase curta e verificável",
  "fatos": ["fato 1 com fonte pública", "fato 2"],
  "avaliacoes_reais": [["Nome", "trecho literal"]],
  "link": "https://casavivaavida-lencois.netlify.app",
  "abertura": "Oi, tudo certo? Aqui é o Isaac. Vi que a {EMPRESA} {fato}, mas ainda não tem site, então tomei a liberdade de fazer um pra vocês. Olha como ficou:\n{link}\n{benefício do segmento}\nCurtiu?",
  "sinais_preco": "porte, nº de quartos/serviços, ticket aparente"
}
```
Abertura: mensagem única, máx. 4 linhas, sem travessão, sem dizer que sou da cidade, sem inventar nada.

## 4. Evitar os problemas de antes
- **Extensão do Maps caiu:** não pare. Siga navegando no Google Maps pelo Chrome e anotando à mão. Salve o progresso da pesquisa em arquivo a cada lead, para nada se perder.
- **Foto bloqueada:** use Unsplash/Pexels (permitidos na seção 0). Se falhar, ilustração SVG própria, avisada na faixa. Nunca foto da empresa sem autorização.
- **Erro de servidor / sessão parada:** o /loop retoma. Ao retomar, leia sistema/esteira.md e sistema/STATUS.md e continue do último lead incompleto.
- **Dúvida de critério:** decida pelo padrão escrito e registre a decisão em sistema/DECISOES.md. Não pergunte.
- **Domínio recém-registrado ou site em construção:** descarte (como a Hospedagem do Sítio).

## 5. Relatório
A cada lead empurrado para a fila, 2 linhas no STATUS.md (quem, insight, hash). No fim do dia, um resumo em relatorios/metricas.md.
