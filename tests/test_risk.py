from autotrader.models import MarketTick, Signal, SignalAction, Side
from autotrader.risk import RiskLimits, RiskManager


def test_builds_buy_order_with_position_limit() -> None:
    manager = RiskManager(RiskLimits(max_position_pct=0.2, max_daily_loss_pct=0.03), 10_000)
    tick = MarketTick(symbol="BTCUSDT", price=100)
    signal = Signal(symbol="BTCUSDT", action=SignalAction.BUY)

    order = manager.build_order(signal, tick, cash=10_000, current_position=0)

    assert order is not None
    assert order.side == Side.BUY
    assert order.quantity == 20


def test_skips_sell_when_no_position() -> None:
    manager = RiskManager(RiskLimits(max_position_pct=0.2, max_daily_loss_pct=0.03), 10_000)
    tick = MarketTick(symbol="BTCUSDT", price=100)
    signal = Signal(symbol="BTCUSDT", action=SignalAction.SELL)

    assert manager.build_order(signal, tick, cash=10_000, current_position=0) is None
