# Arquitetura da operação — Fase 1

## Ferramentas avaliadas

| Função | Escolha | Por quê | Custo | Status |
|---|---|---|---|---|
| Descoberta + reputação | **Google Places API (New)** — Text Search | Única fonte com nota, nº de avaliações, telefone, horário e `websiteUri` estruturados para negócios BR | 1.000 buscas/mês grátis (até 20 empresas cada = ~20 mil empresas); depois ~US$ 35/mil | ⏳ falta a chave |
| Comentários dos clientes | Places API — Place Details (só nos qualificados) | Lê avaliações reais para a pesquisa individual | cota grátis separada | ⏳ mesma chave |
| Busca na web (WebSearch) | Apoio, não fonte principal | Testado: resultados são dos EUA e diretórios genéricos; não serve para descobrir negócios locais | — | ✅ disponível |
| OpenStreetMap / Receita (BrasilAPI) | Descartado por enquanto | Sem avaliações; acesso bloqueado na rede atual | grátis | ❌ |
| Apollo, Clay, Lusha, ZoomInfo | Descartados | Foco em empresas B2B grandes, cobertura fraca de pequeno comércio local; pagos | US$ 49+/mês | — |
| CRM | **Planilha (CSV → Google Sheets no seu Drive)** | O conector do Google Drive está disponível; grátis; o senhor vê tudo no celular. HubSpot/Notion/monday falharam ao conectar | grátis | ✅ CSV pronto / Sheets a conectar |
| Sites demonstrativos | HTML estático feito sob medida | Rápido, leve, nota alta no PageSpeed, sem custo | grátis | ✅ |
| Hospedagem das demos | **Netlify** (ou Cloudflare Pages) | Deploy por API, link próprio por cliente, domínio depois | grátis | ⏳ precisa de conta/token |
| Envio de mensagens | WhatsApp Web (navegador do Jarvis) | Já testado; envio 1 a 1 | grátis | ✅ (cai a cada 2h no servidor) |
| Automação contínua | Claude Code no seu computador + tarefas agendadas | Servidor na nuvem desliga; no seu PC roda o dia todo | grátis | ⏳ |
| n8n / Make | Adiar | Só valem a pena com volume; hoje o Jarvis faz a orquestração | — | — |

## Funil (script `scripts/descobrir.py`)

1. Busca "nicho em cidade" no Places → até 60 empresas por busca.
2. Classifica site: sem site (25 pts), "site" que é Instagram/Linktree (20), site real (0 → descartar).
3. Pontua 0–100 com os pesos da diretriz. "Oportunidade" fica provisória (5/10) até a pesquisa individual.
4. Grava no `crm.csv` (sem duplicar) com evidências e etapa.
5. Top leads → **verificação manual**: busco o nome no Google/Instagram para confirmar que não existe site difícil de achar.

## Limites (o que depende de quem)

| Ação | Quem |
|---|---|
| Buscar, pontuar, pesquisar, criar demo, escrever mensagens | Jarvis, direto |
| Dados do Google Places | Depende da chave (senhor cria) |
| Publicar demos | Depende de conta Netlify (senhor cria) |
| Primeiras mensagens a clientes | Jarvis prepara → **senhor aprova** → Jarvis envia |
| Fechar preço, receber Pix, registrar domínio | Senhor |

## Regras fixas
- Demo identificada como "demonstração não oficial"; só dados públicos reais; fotos ilustrativas com licença livre.
- Nada de avaliações, preços ou certificações inventados.
- Pediu para parar → etapa "15-Não contatar" e site da demo removido.
- Dados de leads nunca vão para este repositório (é público).
