from datetime import datetime
from decimal import Decimal

from sqlalchemy import JSON, DateTime, Enum, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, TimestampMixin
from app.models.enums import OrderStatus


class Order(TimestampMixin, Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    shopify_order_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    order_name: Mapped[str] = mapped_column(String(64))  # "#1001"
    placed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    # Cliente
    customer_name: Mapped[str | None] = mapped_column(String(255))
    customer_email: Mapped[str | None] = mapped_column(String(255))
    customer_phone: Mapped[str | None] = mapped_column(String(64))
    customer_document: Mapped[str | None] = mapped_column(String(32))  # CPF/CNPJ
    shipping_address: Mapped[dict] = mapped_column(JSON, default=dict)

    # [{"variant_id": 3, "shopify_variant_id": "...", "title": "...", "quantity": 1,
    #   "price": "99.90", "supplier_url": "..."}]
    line_items: Mapped[list[dict]] = mapped_column(JSON, default=list)

    currency: Mapped[str] = mapped_column(String(3), default="BRL")
    total_price: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    total_cost: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))  # custo no fornecedor
    financial_status: Mapped[str | None] = mapped_column(String(32))

    status: Mapped[OrderStatus] = mapped_column(
        Enum(OrderStatus, native_enum=False), default=OrderStatus.PENDING, index=True
    )
    supplier_order_id: Mapped[str | None] = mapped_column(String(128))
    tracking_number: Mapped[str | None] = mapped_column(String(128))
    tracking_company: Mapped[str | None] = mapped_column(String(128))
    tracking_url: Mapped[str | None] = mapped_column(String(2048))
    shopify_fulfillment_id: Mapped[str | None] = mapped_column(String(128))
    notes: Mapped[str | None] = mapped_column(Text)

    raw_payload: Mapped[dict | None] = mapped_column(JSON)  # webhook original, para auditoria
