from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class SettingsBase(BaseModel):
    markup_percent: Decimal = Field(ge=0, le=10000)
    gateway_fee_percent: Decimal = Field(ge=0, lt=100)
    gateway_fixed_fee: Decimal = Field(ge=0)
    embedded_shipping: Decimal = Field(ge=0)
    price_ending: Decimal = Field(ge=0, lt=1, description="0.90, 0.97 ou 0 para centavos exatos")
    compare_at_percent: Decimal = Field(ge=0, le=1000)
    min_profit_percent: Decimal = Field(ge=0, lt=100)
    currency: str = Field(min_length=3, max_length=3)
    monitor_interval_minutes: int = Field(ge=5, le=1440)
    auto_update_prices: bool
    auto_zero_stock: bool
    price_change_threshold_percent: Decimal = Field(ge=0, le=100)
    ai_rewrite_enabled: bool
    publish_as_draft: bool


class SettingsOut(SettingsBase):
    model_config = ConfigDict(from_attributes=True)


class SettingsUpdate(BaseModel):
    """Atualização parcial: só os campos enviados são alterados."""
    markup_percent: Decimal | None = Field(default=None, ge=0, le=10000)
    gateway_fee_percent: Decimal | None = Field(default=None, ge=0, lt=100)
    gateway_fixed_fee: Decimal | None = Field(default=None, ge=0)
    embedded_shipping: Decimal | None = Field(default=None, ge=0)
    price_ending: Decimal | None = Field(default=None, ge=0, lt=1)
    compare_at_percent: Decimal | None = Field(default=None, ge=0, le=1000)
    min_profit_percent: Decimal | None = Field(default=None, ge=0, lt=100)
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    monitor_interval_minutes: int | None = Field(default=None, ge=5, le=1440)
    auto_update_prices: bool | None = None
    auto_zero_stock: bool | None = None
    price_change_threshold_percent: Decimal | None = Field(default=None, ge=0, le=100)
    ai_rewrite_enabled: bool | None = None
    publish_as_draft: bool | None = None


class PriceQuoteIn(BaseModel):
    cost: Decimal = Field(ge=0)
    markup_percent: Decimal | None = Field(default=None, ge=0)


class PriceQuoteOut(BaseModel):
    cost: Decimal
    price: Decimal
    compare_at_price: Decimal | None
    gateway_fees: Decimal
    profit: Decimal
    margin_percent: Decimal
    healthy: bool
