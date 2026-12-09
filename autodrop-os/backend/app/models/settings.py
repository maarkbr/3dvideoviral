from decimal import Decimal

from sqlalchemy import Boolean, Integer, Numeric, String
from sqlalchemy.orm import Mapped, Session, mapped_column

from app.db.base import Base, TimestampMixin

SETTINGS_ID = 1


class AppSettings(TimestampMixin, Base):
    """Regras globais de precificação e automação (linha única, id=1)."""

    __tablename__ = "settings"

    id: Mapped[int] = mapped_column(primary_key=True, default=SETTINGS_ID)

    # Precificação
    markup_percent: Mapped[Decimal] = mapped_column(Numeric(7, 2), default=Decimal("150"))
    gateway_fee_percent: Mapped[Decimal] = mapped_column(Numeric(5, 2), default=Decimal("4.99"))
    gateway_fixed_fee: Mapped[Decimal] = mapped_column(Numeric(8, 2), default=Decimal("0.00"))
    embedded_shipping: Mapped[Decimal] = mapped_column(Numeric(8, 2), default=Decimal("0.00"))
    price_ending: Mapped[Decimal] = mapped_column(Numeric(3, 2), default=Decimal("0.90"))
    compare_at_percent: Mapped[Decimal] = mapped_column(Numeric(7, 2), default=Decimal("40"))
    min_profit_percent: Mapped[Decimal] = mapped_column(Numeric(5, 2), default=Decimal("25"))
    currency: Mapped[str] = mapped_column(String(3), default="BRL")

    # Watchdog
    monitor_interval_minutes: Mapped[int] = mapped_column(Integer, default=60)
    auto_update_prices: Mapped[bool] = mapped_column(Boolean, default=True)
    auto_zero_stock: Mapped[bool] = mapped_column(Boolean, default=True)
    price_change_threshold_percent: Mapped[Decimal] = mapped_column(Numeric(5, 2), default=Decimal("1"))

    # Importação
    ai_rewrite_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    publish_as_draft: Mapped[bool] = mapped_column(Boolean, default=True)


def ensure_settings_row(db: Session) -> AppSettings:
    row = db.get(AppSettings, SETTINGS_ID)
    if row is None:
        row = AppSettings(id=SETTINGS_ID)
        db.add(row)
        db.commit()
        db.refresh(row)
    return row
