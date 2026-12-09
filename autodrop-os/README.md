# AutoDrop OS

Plataforma privada e self-hosted de automação de dropshipping para Shopify.

```
autodrop-os/
├── backend/                  FastAPI + SQLAlchemy + cliente Shopify GraphQL
│   ├── app/
│   │   ├── core/config.py        leitura do .env
│   │   ├── db/                   engine, sessão, base dos modelos
│   │   ├── models/               Product, Variant, Order, PriceLog, AppSettings
│   │   ├── schemas/              contratos da API (Pydantic)
│   │   ├── services/
│   │   │   ├── shopify/          cliente GraphQL (auth, retry, throttle)
│   │   │   └── pricing.py        precificação dinâmica + trava de lucro
│   │   ├── api/routes/           /api/health, /api/shopify/status, /api/settings
│   │   └── main.py
│   ├── scripts/check_shopify.py  teste de conexão pelo terminal
│   ├── tests/                    pytest (20 testes)
│   └── .env.example
└── frontend/                 Next.js 16 + Tailwind 4 + base shadcn/ui (tema escuro)
```

## Rodando localmente

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # preencha as credenciais da Shopify
uvicorn app.main:app --reload --port 8000
```

O banco SQLite é criado sozinho em `backend/data/autodrop.db` na primeira execução.
A documentação interativa fica em http://localhost:8000/docs.

Testar a conexão com a loja:

```bash
python -m scripts.check_shopify
```

Rodar os testes:

```bash
python -m pytest -q
```

### Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev                   # http://localhost:3000
```

## Credenciais da Shopify

Há dois jeitos, e o backend aceita os dois:

**A) App do Dev Dashboard (apps novos).** Em *Configurações → Apps → Desenvolver apps*, crie o
app no Dev Dashboard, configure os escopos abaixo, instale na loja e copie **Client ID** e
**Client secret** para `SHOPIFY_CLIENT_ID` / `SHOPIFY_CLIENT_SECRET`. O backend obtém e renova o
token sozinho (client credentials).

**B) Token fixo `shpat_...`** de um app personalizado antigo: coloque em `SHOPIFY_ACCESS_TOKEN`.

Escopos usados pelo sistema completo:

```
read_products, write_products, read_inventory, write_inventory, read_locations,
read_orders, read_merchant_managed_fulfillment_orders, write_merchant_managed_fulfillment_orders
```

`GET /api/shopify/status` e o script `check_shopify` mostram quais escopos ainda faltam.

## Precificação

```
preço = ((custo + frete_embutido) × (1 + markup%) + taxa_fixa) ÷ (1 − taxa_gateway%)
        → arredondado para cima até o final psicológico (,90 / ,97)
```

Dividir pela taxa do gateway faz o markup incidir sobre o que realmente entra no caixa.
Se a margem líquida ficar abaixo de `min_profit_percent`, o preço é marcado como não saudável.
Simule em `POST /api/settings/pricing/preview` com `{"cost": 37.5}`.

## Roadmap

- [x] **Fase 1**: monorepo, modelos, SQLite, cliente Shopify GraphQL, regras de preço, base do dashboard
- [ ] **Fase 2**: scraper Playwright universal + pipeline de IA + importação para a Shopify
- [ ] **Fase 3**: Watchdog 24/7 (preço/estoque) + webhooks `orders/create` com validação HMAC
- [ ] **Fase 4**: dashboard completo (produtos, importador, pedidos, configurações)

Para migrar para PostgreSQL, troque `DATABASE_URL` e instale `psycopg[binary]`. Antes de ter dados
em produção, vale adicionar Alembic para migrações (hoje as tabelas são criadas com `create_all`).
