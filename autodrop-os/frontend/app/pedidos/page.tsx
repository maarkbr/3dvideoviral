import { ComingSoon } from "@/components/coming-soon";

export default function PedidosPage() {
  return (
    <ComingSoon title="Pedidos" phase={3}>
      Fila de pedidos vindos do webhook da Shopify, com dados de envio, link do fornecedor e campo de rastreio.
    </ComingSoon>
  );
}
