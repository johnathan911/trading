from abc import ABC, abstractmethod
from collections.abc import Sequence

from autotrader.models import MarketTick, Signal


class Strategy(ABC):
    """Interface chung cho moi strategy giao dich."""

    @abstractmethod
    def on_tick(self, tick: MarketTick, history: Sequence[MarketTick]) -> Signal:
        """Nhan tick moi va lich su gia, sau do tra ve tin hieu BUY/SELL/HOLD."""
        raise NotImplementedError
