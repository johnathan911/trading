from dataclasses import dataclass

from autotrader.brokers.paper import PaperBroker
from autotrader.models import MarketTick
from autotrader.risk import RiskLimits, RiskManager
from autotrader.strategies.base import Strategy


@dataclass(frozen=True)
class BacktestResult:
    """Ket qua tom tat sau khi chay backtest."""

    final_cash: float
    final_position: float
    last_price: float
    equity: float


def run_backtest(
    symbol: str,
    ticks: list[MarketTick],
    strategy: Strategy,
    starting_cash: float,
    limits: RiskLimits,
) -> BacktestResult:
    """Chay strategy tren du lieu qua khu bang paper broker va tra ve equity cuoi."""
    broker = PaperBroker(starting_cash=starting_cash)
    risk_manager = RiskManager(limits=limits, starting_equity=starting_cash)
    history: list[MarketTick] = []

    for tick in ticks:
        # Backtest dung cung luong voi live: strategy -> risk -> broker.
        signal = strategy.on_tick(tick, history)
        order = risk_manager.build_order(
            signal=signal,
            tick=tick,
            cash=broker.cash(),
            current_position=broker.position(symbol),
        )
        if order is not None:
            broker.place_order(order)
        history.append(tick)

    last_price = ticks[-1].price if ticks else 0.0
    final_position = broker.position(symbol)
    # Equity = tien mat + gia tri vi the con lai theo gia cuoi cung.
    equity = broker.cash() + final_position * last_price
    return BacktestResult(
        final_cash=broker.cash(),
        final_position=final_position,
        last_price=last_price,
        equity=equity,
    )
