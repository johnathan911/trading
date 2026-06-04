from collections.abc import Iterable

from rich.console import Console

from autotrader.brokers.base import Broker
from autotrader.models import MarketTick
from autotrader.risk import RiskManager
from autotrader.strategies.base import Strategy


class TradingEngine:
    """Dieu phoi luong chay: data -> strategy -> risk -> broker."""

    def __init__(
        self,
        broker: Broker,
        strategy: Strategy,
        risk_manager: RiskManager,
        console: Console | None = None,
    ) -> None:
        """Nhan cac thanh phan phu thuoc de engine co the chay voi broker/strategy khac nhau."""
        self.broker = broker
        self.strategy = strategy
        self.risk_manager = risk_manager
        self.console = console or Console()
        self.history: list[MarketTick] = []

    def run(self, ticks: Iterable[MarketTick]) -> None:
        """Xu ly tung tick gia va dat lenh neu strategy + risk manager cho phep."""
        for tick in ticks:
            signal = self.strategy.on_tick(tick, self.history)
            order = self.risk_manager.build_order(
                signal=signal,
                tick=tick,
                cash=self.broker.cash(),
                current_position=self.broker.position(tick.symbol),
            )

            if order is not None:
                # Chi goi broker khi risk manager da tao order hop le.
                fill = self.broker.place_order(order)
                self.console.print(
                    f"{fill.order.side.upper()} {fill.order.quantity} "
                    f"{fill.order.symbol} @ {fill.order.price}"
                )
            else:
                self.console.print(f"HOLD {tick.symbol} @ {tick.price}")

            # Luu tick sau khi xu ly de lan sau strategy co lich su day du.
            self.history.append(tick)
