from collections.abc import Sequence

from autotrader.models import MarketTick, Signal, SignalAction
from autotrader.strategies.base import Strategy


class MovingAverageCrossStrategy(Strategy):
    """Strategy mau: mua khi MA ngan han vuot MA dai han, ban khi nguoc lai."""

    def __init__(self, short_window: int = 3, long_window: int = 5) -> None:
        """Khoi tao kich thuoc cua hai duong trung binh dong."""
        if short_window >= long_window:
            raise ValueError("short_window must be smaller than long_window")
        self.short_window = short_window
        self.long_window = long_window

    def on_tick(self, tick: MarketTick, history: Sequence[MarketTick]) -> Signal:
        """Tinh tin hieu dua tren gia hien tai va cac tick da co trong lich su."""
        prices = [item.price for item in [*history, tick]]
        if len(prices) < self.long_window:
            # Chua du du lieu de tinh MA dai han, nen khong vao lenh.
            return Signal(symbol=tick.symbol, action=SignalAction.HOLD, confidence=0.0)

        short_avg = sum(prices[-self.short_window :]) / self.short_window
        long_avg = sum(prices[-self.long_window :]) / self.long_window

        # MA ngan han cao hon MA dai han: xu huong ngan han dang manh len.
        if short_avg > long_avg:
            return Signal(symbol=tick.symbol, action=SignalAction.BUY, confidence=0.6)
        # MA ngan han thap hon MA dai han: xu huong ngan han dang yeu di.
        if short_avg < long_avg:
            return Signal(symbol=tick.symbol, action=SignalAction.SELL, confidence=0.6)
        return Signal(symbol=tick.symbol, action=SignalAction.HOLD, confidence=0.0)
