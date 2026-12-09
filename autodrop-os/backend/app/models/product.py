from datetime import datetime
from decimal import Decimal

from sqlalchemy import JSON, Boolean, DateTime, Enum, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin
from app.models.enums import ProductStatus, StockStatus, Supplier

Money = Numeric(12, 2)


class Product(TimestampMixin, Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Origem
    supplier: Mapped[Supplier] = mapped_column(Enum(Supplier, native_enum=False), default=Supplier.GENERIC)
    source_url: Mapped[str] = mapped_column(String(2048), unique=True, index=True)
    source_title: Mapped[str | None] = mapped_column(String(512))

    # Conteúdo publicado (após IA)
    title: Mapped[str] = mapped_column(String(512))
    description_html: Mapped[str | None] = mapped_column(Text)
    images: Mapped[list[str]] = mapped_column(JSON, default=list)
    tags: Mapped[list[str]] = mapped_column(JSON, default=list)
    currency: Mapped[str] = mapped_column(String(3), default="BRL")

    # Preço de referência (menor variante); preço real fica em Variant
    cost_price: Mapped[Decimal | None] = mapped_column(Money)
    sell_price: Mapped[Decimal | None] = mapped_column(Money)
    markup_override: Mapped[Decimal | None] = mapped_column(Numeric(7, 2))  # % por produto

    status: Mapped[ProductStatus] = mapped_column(
        Enum(ProductStatus, native_enum=False), default=ProductStatus.DRAFT, index=True
    )
    stock_status: Mapped[StockStatus] = mapped_column(
        Enum(StockStatus, native_enum=False), default=StockStatus.UNKNOWN
    )

    # Vínculo Shopify (GIDs: gid://shopify/Product/123)
    shopify_product_id: Mapped[str | None] = mapped_column(String(128), unique=True)
    shopify_handle: Mapped[str | None] = mapped_column(String(255))

    # Watchdog
    monitoring_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_error: Mapped[str | None] = mapped_column(Text)
    consecutive_failures: Mapped[int] = mapped_column(Integer, default=0)

    variants: Mapped[list["Variant"]] = relationship(
        back_populates="product", cascade="all, delete-orphan", order_by="Variant.id"
    )


class Variant(TimestampMixin, Base):
    __tablename__ = "variants"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="CASCADE"), index=True)

    sku: Mapped[str | None] = mapped_column(String(128), index=True)
    title: Mapped[str] = mapped_column(String(255), default="Default")
    # Ex.: {"Cor": "Preto", "Tamanho": "M"}
    options: Mapped[dict[str, str]] = mapped_column(JSON, default=dict)
    image_url: Mapped[str | None] = mapped_column(String(2048))

    # Fornecedor
    supplier_variant_id: Mapped[str | None] = mapped_column(String(255))
    supplier_url: Mapped[str | None] = mapped_column(String(2048))  # link já com a variante selecionada
    cost_price: Mapped[Decimal | None] = mapped_column(Money)
    shipping_cost: Mapped[Decimal | None] = mapped_column(Money)
    supplier_stock: Mapped[int | None] = mapped_column(Integer)
    available: Mapped[bool] = mapped_column(Boolean, default=True)

    # Shopify
    price: Mapped[Decimal | None] = mapped_column(Money)
    compare_at_price: Mapped[Decimal | None] = mapped_column(Money)
    shopify_variant_id: Mapped[str | None] = mapped_column(String(128), unique=True)
    shopify_inventory_item_id: Mapped[str | None] = mapped_column(String(128))

    product: Mapped[Product] = relationship(back_populates="variants")
