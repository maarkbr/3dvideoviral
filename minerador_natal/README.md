# Minerador de Produtos de Natal (Meta Ad Library + TikTok)

Busca anúncios **ativos no Brasil** na Biblioteca de Anúncios da Meta e tendências no TikTok,
cruza as duas fontes e dá um **`score_validacao` (0 a 100)** para cada produto, priorizando o que
tem **estoque no Brasil** (entrega antes do Natal), **sinais de escala** e **apelo de presente**.

> **Onde rodar:** no seu PC (Windows, Mac ou Linux). A Meta e o TikTok bloqueiam IPs de servidores
> e datacenters com muito mais facilidade do que uma conexão residencial.

---

## 1. Instalação (uma vez)

Requer **Python 3.10+**.

```bash
cd minerador_natal
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# Linux / Mac
source .venv/bin/activate
```

Instale as dependências e o Chromium do Playwright:

```bash
pip install -r requirements.txt
```

```bash
python -m playwright install chromium
```

Crie seu arquivo de configuração:

```bash
cp .env.example .env
```

(no Windows: `copy .env.example .env`)

## 2. Teste sem internet (modo demo)

```bash
python main.py --demo
```

Roda todo o pipeline com **dados fictícios** de `dados_exemplo/`. Serve para conferir se a
instalação está certa e entender o relatório.

Testes automatizados (incluem um teste com navegador real contra um servidor local):

```bash
python -m pytest -q
```

## 3. Execução real

```bash
python main.py
```

Opções úteis:

| Comando | O que faz |
|---|---|
| `python main.py --fontes meta` | Só a Meta Ad Library |
| `python main.py --fontes tiktok` | Só o TikTok |
| `python main.py --visivel` | Abre o navegador na tela (para ver o que está acontecendo ou resolver captcha) |
| `python main.py --sem-landing` | Não visita as landing pages (mais rápido) |
| `python main.py --llm` | Ativa a classificação por IA (ver seção 6) |
| `python main.py --top 30 -v` | Mostra 30 itens no relatório, com log detalhado |

### Saídas (pasta `saida/`)
- **`produtos_minerados_natal.csv`**: um produto por linha, ordenado pelo maior `score_validacao`.
  O separador é `;` e a codificação UTF-8 com BOM, então abre direto no Excel em português.
- **`tiktok_tendencias_natal.csv`**: hashtags e vídeos com visualizações e engajamento.
- **Relatório no terminal** com o top N, os sinais encontrados e alertas de importação.

## 4. Se vier vazio (login, captcha ou bloqueio)

1. No `.env`, defina `HEADLESS=false` e `PERFIL_NAVEGADOR=perfil_chrome`.
2. Rode `python main.py --fontes meta --visivel`. Quando o navegador abrir, **faça login no
   Facebook** ou resolva o captcha manualmente. Repita com `--fontes tiktok` para logar no TikTok.
3. O login fica salvo na pasta `perfil_chrome/`. As próximas execuções podem voltar a `HEADLESS=true`.
4. Aumente `ATRASO_MIN` e `ATRASO_MAX` e reduza o número de palavras por rodada.

**Não compartilhe a pasta `perfil_chrome/`**: ela contém sua sessão logada. Ela já está no `.gitignore`.

## 5. Como o score é calculado

| Componente | Peso | Sinais |
|---|---|---|
| **Estoque Brasil** | 35 | "Full", "envio nacional", "pronta entrega", "envio imediato", "Correios", "Sedex/PAC", transportadoras BR, "SP/São Paulo", "sem taxas", "chega antes do Natal", "nota fiscal". Procurados na **copy e na landing page**. **Penaliza** "20 a 40 dias", "envio internacional", "importado da China", "AliExpress". |
| **Escala** | 35 | `anuncios_semelhantes` (o "N anúncios usam este criativo e texto" da Meta), nº de anúncios para a **mesma landing page**, nº de anúncios da **mesma página** e dias no ar. |
| **Apelo natalino** | 20 | Natal, presente, amigo secreto, ceia/fim de ano, urgência ("só hoje", "últimas unidades"), escassez, oferta. |
| **Sinal TikTok** | 10 | Palavras da copy que também aparecem nos vídeos em alta, ponderadas pelas visualizações. |

- Só entram anúncios **ativos há pelo menos `META_DIAS_MINIMOS_ATIVO` dias** (padrão 7): quem
  paga anúncio por mais de uma semana provavelmente está vendendo.
- Anúncios que levam para a **mesma URL** são agrupados como um produto só, e o representante é o
  anúncio mais antigo.
- Com `--llm`: `score_validacao = 70% regras + 30% IA`.

## 6. Classificação por IA (opcional)

Usa a API do Claude para dar notas de estoque BR, apelo de Natal e potencial de dropshipping,
com o resultado em JSON validado por schema.

```bash
ant auth login   # ou defina ANTHROPIC_API_KEY no .env
```

```bash
python main.py --llm
```

- Modelo: `LLM_MODELO` (padrão `claude-opus-5-5`, com esforço baixo).
- Só classifica os `LLM_MAX_ITENS` primeiros (padrão 25) para controlar o custo da API, que é
  cobrado à parte da assinatura do Claude.
- Se o modelo recusar uma solicitação, a API tenta outro modelo automaticamente (fallback no servidor).
- Sem credencial, o programa só avisa e segue com as regras.

## 7. Estrutura

```
minerador_natal/
├── main.py                  # CLI e orquestração
├── requirements.txt
├── .env.example
├── minerador/
│   ├── config.py            # leitura do .env
│   ├── navegador.py         # Playwright: UA rotativo, atrasos, popups, rolagem, timeouts
│   ├── meta_ads.py          # Ad Library: rede (GraphQL) → HTML → DOM (3 camadas)
│   ├── tiktok.py            # Creative Center (hashtags, top ads) + tiktok.com/tag
│   ├── landing.py           # leitura leve das landing pages (httpx)
│   ├── classificador.py     # regras de negócio e score_validacao
│   ├── llm.py               # classificação opcional com Claude
│   ├── saida.py             # CSV + relatório
│   ├── modelos.py           # dataclasses
│   └── util_json.py         # extração de JSON de respostas e HTML
├── dados_exemplo/           # dados FICTÍCIOS para --demo e testes
└── tests/
```

## 8. Robustez e limites (leia antes de usar)

- **Seletores mudam.** A coleta lê primeiro os **dados JSON que a página já carrega** (rede e
  HTML), que mudam bem menos que o CSS. O texto visível é só o último recurso. Se uma fonte
  falhar, o programa registra um aviso e segue com as outras; nunca para no meio.
- **Termos de uso.** Meta e TikTok restringem coleta automatizada. Use para **pesquisa própria**,
  em volume baixo e com os atrasos configurados. Não revenda nem republique os dados. O risco de
  bloqueio temporário de IP ou de conta é seu: prefira não usar sua conta principal de anúncios
  no perfil do navegador.
- **TikTok sem login** costuma mostrar pouco ou nada em `tiktok.com/tag/...`. O Creative Center é
  mais estável. Use o perfil logado (seção 4) se precisar dos vídeos.
- **Score é triagem, não validação final.** Antes de anunciar, confira manualmente: fornecedor
  nacional real, prazo até o cliente, avaliações e margem (custo + frete + taxas + anúncio).
- Estes fluxos foram testados com dados simulados e um servidor local. As páginas reais da Meta e
  do TikTok ainda não foram acessadas a partir deste código. Na primeira execução real, rode com
  `--visivel -v` e acompanhe.
