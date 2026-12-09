"""Regra de Precificação Dinâmica + Trava de Lucro Mínimo.

preço = ((custo + frete_embutido) * (1 + markup%) + taxa_fixa) / (1 - taxa_gateway%)
arredondado PARA CIMA até o final psicológico (ex.: ,90).

Dividir pela taxa do gateway garante que o markup é aplicado sobre o valor
que realmente entra no caixa, não sobre o preço bruto.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
HUNDRED = Decimal("100")


@dataclass(frozen=True)
class PricingRules:
    markup_percent: Decimal = Decimal("150")
    gateway_fee_percent: Decimal = Decimal("4.99")
    gateway_fixed_fee: Decimal = Decimal("0")
    embedded_shipping: Decimal = Decimal("0")
    price_ending: Decimal = Decimal("0.90")
    compare_at_percent: Decimal = Decimal("40")
    min_profit_percent: Decimal = Decimal("25")

    @classmethod
    def from_settings(cls, s, markup_override: Decimal | None = None) -> "PricingRules":
        return cls(
            markup_percent=Decimal(markup_override if markup_override is not None else s.markup_percent),
            gateway_fee_percent=Decimal(s.gateway_fee_percent),
            gateway_fixed_fee=Decimal(s.gateway_fixed_fee),
            embedded_shipping=Decimal(s.embedded_shipping),
            price_ending=Decimal(s.price_ending),
            compare_at_percent=Decimal(s.compare_at_percent),
            min_profit_percent=Decimal(s.min_profit_percent),
        )


@dataclass(frozen=True)
class PriceQuote:
    cost: Decimal
    price: Decimal
    compare_at_price: Decimal | None
    gateway_fees: Decimal
    profit: Decimal
    margin_percent: Decimal
    healthy: bool  # margem >= trava mínima


def round_to_ending(value: Decimal, ending: Decimal) -> Decimal:
    """Arredonda para cima até o próximo valor terminado em `ending` (ex.: 47.12 -> 47.90)."""
    value = Decimal(value)
    if ending <= 0 or ending >= 1:
        return value.quantize(CENT, rounding=ROUND_CEILING)
    whole = value.to_integral_value(rounding="ROUND_FLOOR")
    candidate = whole + ending
    if candidate < value.quantize(CENT, rounding=ROUND_CEILING):
        candidate += 1
    return candidate.quantize(CENT)


def evaluate(price: Decimal, cost: Decimal, rules: PricingRules) -> PriceQuote:
    """Calcula lucro e margem de um preço de venda já definido."""
    price, cost = Decimal(price), Decimal(cost)
    fees = (price * rules.gateway_fee_percent / HUNDRED + rules.gateway_fixed_fee).quantize(
        CENT, ROUND_HALF_UP
    )
    profit = (price - fees - cost - rules.embedded_shipping).quantize(CENT, ROUND_HALF_UP)
    margin = (profit / price * HUNDRED).quantize(CENT, ROUND_HALF_UP) if price > 0 else Decimal("0")
    return PriceQuote(
        cost=cost.quantize(CENT),
        price=price.quantize(CENT),
        compare_at_price=None,
        gateway_fees=fees,
        profit=profit,
        margin_percent=margin,
        healthy=margin >= rules.min_profit_percent,
    )


def quote(cost: Decimal, rules: PricingRules) -> PriceQuote:
    """Gera o preço de venda sugerido a partir do custo no fornecedor."""
    cost = Decimal(cost)
    if cost < 0:
        raise ValueError("Custo não pode ser negativo.")
    fee_factor = 1 - rules.gateway_fee_percent / HUNDRED
    if fee_factor <= 0:
        raise ValueError("Taxa de gateway deve ser menor que 100%.")

    target_net = (cost + rules.embedded_shipping) * (1 + rules.markup_percent / HUNDRED)
    raw_price = (target_net + rules.gateway_fixed_fee) / fee_factor
    price = round_to_ending(raw_price, rules.price_ending)

    compare_at = None
    if rules.compare_at_percent > 0:
        compare_at = round_to_ending(price * (1 + rules.compare_at_percent / HUNDRED), rules.price_ending)

    q = evaluate(price, cost, rules)
    return PriceQuote(**{**q.__dict__, "compare_at_price": compare_at})
