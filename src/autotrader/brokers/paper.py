from collections import defaultdict

from autotrader.brokers.base import Broker
from autotrader.models import Fill, Order, Side


class PaperBroker(Broker):
    """Broker gia lap de test bot ma khong gui lenh that ra thi truong."""

    def __init__(self, starting_cash: float) -> None:
        """Khoi tao tai khoan paper voi tien mat ban dau va vi the rong."""
        self._cash = starting_cash
        self._positions: dict[str, float] = defaultdict(float)

    def place_order(self, order: Order) -> Fill:
        """Gia lap khop lenh ngay tai gia order va cap nhat tien/vi the."""
        notional = order.quantity * order.price

        if order.side == Side.BUY:
            # BUY lam giam tien mat va tang vi the.
            if notional > self._cash:
                raise ValueError("insufficient cash for paper order")
            self._cash -= notional
            self._positions[order.symbol] += order.quantity
        else:
            # SELL lam tang tien mat va giam vi the.
            if order.quantity > self._positions[order.symbol]:
                raise ValueError("insufficient position for paper sell")
            self._cash += notional
            self._positions[order.symbol] -= order.quantity

        return Fill(order=order)

    def cash(self) -> float:
        """Tra ve so du tien mat cua tai khoan paper."""
        return self._cash

    def position(self, symbol: str) -> float:
        """Tra ve vi the paper hien tai cua symbol."""
        return self._positions[symbol]
