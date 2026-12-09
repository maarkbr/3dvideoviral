from decimal import Decimal as D

import pytest

from app.services.pricing import PricingRules, evaluate, quote, round_to_ending


@pytest.mark.parametrize("value,ending,expected", [
    ("47.12", "0.90", "47.90"),
    ("47.90", "0.90", "47.90"),
    ("47.91", "0.90", "48.90"),
    ("47.00", "0.97", "47.97"),
    ("99.98", "0.97", "100.97"),
    ("12.341", "0", "12.35"),
])
def test_round_to_ending(value, ending, expected):
    assert round_to_ending(D(value), D(ending)) == D(expected)


def test_quote_applies_markup_and_gateway_fee():
    rules = PricingRules(markup_percent=D("100"), gateway_fee_percent=D("5"),
                         price_ending=D("0.90"), compare_at_percent=D("0"))
    q = quote(D("20"), rules)
    # (20 * 2) / 0.95 = 42.105 -> 42.90
    assert q.price == D("42.90")
    assert q.compare_at_price is None
    assert q.gateway_fees == D("2.15")
    assert q.profit == D("20.75")
    assert q.healthy


def test_quote_includes_shipping_fixed_fee_and_compare_at():
    rules = PricingRules(markup_percent=D("50"), gateway_fee_percent=D("0"),
                         gateway_fixed_fee=D("1"), embedded_shipping=D("10"),
                         price_ending=D("0.90"), compare_at_percent=D("40"))
    q = quote(D("30"), rules)
    # (30 + 10) * 1.5 + 1 = 61 -> 61.90 ; compare 61.90*1.4 = 86.66 -> 86.90
    assert q.price == D("61.90")
    assert q.compare_at_price == D("86.90")
    assert q.profit == D("20.90")


def test_margin_lock_flags_unhealthy_price():
    rules = PricingRules(gateway_fee_percent=D("5"), min_profit_percent=D("25"))
    q = evaluate(D("50.00"), D("40.00"), rules)
    assert q.margin_percent == D("15.00")
    assert not q.healthy


def test_invalid_inputs():
    with pytest.raises(ValueError):
        quote(D("-1"), PricingRules())
    with pytest.raises(ValueError):
        quote(D("10"), PricingRules(gateway_fee_percent=D("100")))
