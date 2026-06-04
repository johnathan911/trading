from autotrader.backtest import run_backtest
from autotrader.data import demo_ticks
from autotrader.risk import RiskLimits
from autotrader.strategies.moving_average import MovingAverageCrossStrategy


def test_backtest_returns_equity() -> None:
    symbol = "BTCUSDT"
    result = run_backtest(
        symbol=symbol,
        ticks=list(demo_ticks(symbol)),
        strategy=MovingAverageCrossStrategy(),
        starting_cash=10_000,
        limits=RiskLimits(max_position_pct=0.2, max_daily_loss_pct=0.03),
    )

    assert result.equity > 0
