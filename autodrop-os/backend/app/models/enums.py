import enum


class Supplier(str, enum.Enum):
    ALIEXPRESS = "aliexpress"
    MERCADOLIVRE = "mercadolivre"
    AMAZON = "amazon"
    CJ = "cj"
    GENERIC = "generic"


class ProductStatus(str, enum.Enum):
    DRAFT = "draft"            # importado, ainda não publicado
    PUBLISHED = "published"    # ativo na Shopify
    OUT_OF_STOCK = "out_of_stock"
    PAUSED = "paused"          # monitoramento desligado manualmente
    ERROR = "error"


class StockStatus(str, enum.Enum):
    IN_STOCK = "in_stock"
    LOW = "low"
    OUT = "out"
    UNKNOWN = "unknown"


class OrderStatus(str, enum.Enum):
    PENDING = "pending"        # chegou da Shopify, falta comprar no fornecedor
    ORDERED = "ordered"        # comprado no fornecedor
    SHIPPED = "shipped"        # rastreio enviado / fulfillment criado
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    ISSUE = "issue"


class LogEvent(str, enum.Enum):
    PRICE_CHANGE = "price_change"
    STOCK_CHANGE = "stock_change"
    SYNC_OK = "sync_ok"
    SYNC_ERROR = "sync_error"
    MARGIN_ALERT = "margin_alert"
