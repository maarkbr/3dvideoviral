import { CheckCircle2, CircleAlert, Package, ShoppingCart, Store, Sparkles } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { apiGet, type Health, type ShopifyStatus } from "@/lib/api";

export const dynamic = "force-dynamic";

export default async function Overview() {
  const [health, shopify] = await Promise.all([
    apiGet<Health>("/api/health"),
    apiGet<ShopifyStatus>("/api/shopify/status"),
  ]);
  const h = health.data;
  const s = shopify.data;

  return (
    <div className="space-y-8">
      <header>
        <h1 className="text-2xl font-semibold tracking-tight">Visão Geral</h1>
        <p className="text-sm text-muted-foreground">Status do sistema e da conexão com a Shopify.</p>
      </header>

      {!health.ok && (
        <Card className="border-destructive/40">
          <CardContent className="flex items-center gap-3 p-5 text-sm text-destructive">
            <CircleAlert className="size-4" /> {health.error}
          </CardContent>
        </Card>
      )}

      <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <Stat title="Produtos monitorados" value={h?.stats.products ?? "–"} icon={Package} />
        <Stat title="Pedidos pendentes" value={h?.stats.pending_orders ?? "–"} icon={ShoppingCart} />
        <Stat title="Banco de dados" value={h?.database ?? "–"} icon={CheckCircle2} />
        <Stat title="IA" value={h?.ai_provider ?? "–"} icon={Sparkles} />
      </section>

      <Card>
        <CardHeader className="flex-row items-center justify-between">
          <div className="flex items-center gap-2">
            <Store className="size-4 text-muted-foreground" />
            <CardTitle>Conexão Shopify</CardTitle>
          </div>
          {s && "connected" in s && s.connected ? (
            <Badge variant={s.ready ? "success" : "warning"}>{s.ready ? "Conectada" : "Escopos faltando"}</Badge>
          ) : (
            <Badge variant="destructive">Desconectada</Badge>
          )}
        </CardHeader>
        <CardContent className="text-sm">
          {s && "connected" in s && s.connected ? (
            <dl className="grid gap-2 sm:grid-cols-4">
              <Item k="Loja" v={s.shop.name} />
              <Item k="Domínio" v={s.shop.domain} />
              <Item k="Moeda" v={s.shop.currency} />
              <Item k="API" v={s.api_version} />
              {s.missing_scopes.length > 0 && (
                <p className="text-warning sm:col-span-4">
                  Libere no app da Shopify: <span className="font-mono">{s.missing_scopes.join(", ")}</span>
                </p>
              )}
            </dl>
          ) : (
            <p className="text-muted-foreground">
              {shopify.error ?? "Sem conexão."} Preencha <span className="font-mono">backend/.env</span> e
              reinicie o backend.
            </p>
          )}
        </CardContent>
      </Card>
    </div>
  );
}

function Stat({ title, value, icon: Icon }: { title: string; value: React.ReactNode; icon: React.ElementType }) {
  return (
    <Card>
      <CardHeader className="flex-row items-center justify-between">
        <CardTitle>{title}</CardTitle>
        <Icon className="size-4 text-muted-foreground" />
      </CardHeader>
      <CardContent className="text-2xl font-semibold tabular-nums">{value}</CardContent>
    </Card>
  );
}

function Item({ k, v }: { k: string; v: string }) {
  return (
    <div>
      <dt className="text-xs text-muted-foreground">{k}</dt>
      <dd className="font-medium">{v}</dd>
    </div>
  );
}
