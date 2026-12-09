from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, utcnow
from app.models.enums import LogEvent


class PriceLog(Base):
    """Histórico de cada alteração detectada pelo Watchdog ou feita manualmente."""

    __tablename__ = "price_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int | None] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE"), index=True
    )
    variant_id: Mapped[int | None] = mapped_column(ForeignKey("variants.id", ondelete="SET NULL"))
    event: Mapped[LogEvent] = mapped_column(Enum(LogEvent, native_enum=False), index=True)
    field: Mapped[str | None] = mapped_column(String(64))  # cost_price, price, stock...
    old_value: Mapped[str | None] = mapped_column(String(64))
    new_value: Mapped[str | None] = mapped_column(String(64))
    message: Mapped[str | None] = mapped_column(Text)
    source: Mapped[str] = mapped_column(String(32), default="watchdog")  # watchdog|manual|import
    pushed_to_shopify: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, index=True)
