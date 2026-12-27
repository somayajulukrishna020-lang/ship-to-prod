"""Tests for the trade P&L module (chapter 01).

These tests are the spec. Write src/shiptoprod/pnl.py until they all pass:

    $ uv run pytest -v
"""

from decimal import Decimal

import pytest

from shiptoprod.pnl import Trade, open_quantity, realised_pnl


def buy(symbol: str, qty: int, price: str, fee: str = "0") -> Trade:
    return Trade(symbol=symbol, side="BUY", qty=qty, price=Decimal(price), fee=Decimal(fee))


def sell(symbol: str, qty: int, price: str, fee: str = "0") -> Trade:
    return Trade(symbol=symbol, side="SELL", qty=qty, price=Decimal(price), fee=Decimal(fee))


# --- the basics -------------------------------------------------------------


def test_single_round_trip() -> None:
    trades = [buy("INFY", 10, "100"), sell("INFY", 10, "110")]
    assert realised_pnl(trades) == {"INFY": Decimal("100")}


def test_no_trades_means_no_pnl() -> None:
    assert realised_pnl([]) == {}


def test_open_position_is_not_a_loss() -> None:
    # The naive "sells minus buys" would report -1000 here.
    # Nothing was sold, so nothing is realised.
    trades = [buy("TCS", 10, "100")]
    assert realised_pnl(trades) == {"TCS": Decimal("0")}
    assert open_quantity(trades) == {"TCS": 10}


def test_partial_sell() -> None:
    trades = [buy("INFY", 10, "100"), sell("INFY", 4, "120")]
    assert realised_pnl(trades) == {"INFY": Decimal("80")}
    assert open_quantity(trades) == {"INFY": 6}


# --- FIFO: the first lot bought is the first lot sold ------------------------


def test_fifo_across_lots() -> None:
    # Average cost would say 6 x (150 - 150) = 0. FIFO says 5 x (+50) + 1 x (-50) = 200.
    trades = [buy("HDFC", 5, "100"), buy("HDFC", 5, "200"), sell("HDFC", 6, "150")]
    assert realised_pnl(trades) == {"HDFC": Decimal("200")}
    assert open_quantity(trades) == {"HDFC": 4}


def test_symbols_are_kept_separate() -> None:
    trades = [
        buy("INFY", 10, "100"),
        buy("TCS", 5, "300"),
        sell("INFY", 10, "90"),
        sell("TCS", 5, "330"),
    ]
    assert realised_pnl(trades) == {"INFY": Decimal("-100"), "TCS": Decimal("150")}


# --- money must be exact -----------------------------------------------------


def test_fees_reduce_pnl() -> None:
    trades = [buy("INFY", 10, "100", fee="2"), sell("INFY", 10, "110", fee="3")]
    assert realised_pnl(trades) == {"INFY": Decimal("95")}


def test_decimal_is_exact() -> None:
    # With floats, 3 x (0.2 - 0.1) is 0.30000000000000004.
    trades = [buy("PENNY", 3, "0.1"), sell("PENNY", 3, "0.2")]
    assert realised_pnl(trades) == {"PENNY": Decimal("0.3")}


def test_float_price_is_rejected() -> None:
    with pytest.raises(TypeError):
        Trade(symbol="INFY", side="BUY", qty=1, price=100.5, fee=Decimal("0"))  # type: ignore[arg-type]


# --- bad input fails loudly, not silently -----------------------------------


def test_selling_more_than_held_raises() -> None:
    with pytest.raises(ValueError, match="INFY"):
        realised_pnl([buy("INFY", 5, "100"), sell("INFY", 6, "110")])


@pytest.mark.parametrize("qty", [0, -5])
def test_non_positive_quantity_is_rejected(qty: int) -> None:
    with pytest.raises(ValueError):
        buy("INFY", qty, "100")


def test_unknown_side_is_rejected() -> None:
    with pytest.raises(ValueError):
        Trade(symbol="INFY", side="HOLD", qty=1, price=Decimal("1"), fee=Decimal("0"))  # type: ignore[arg-type]
