from dataclasses import dataclass

from autotrader.models import MarketTick, Order, Side, Signal, SignalAction


@dataclass(frozen=True)
class RiskLimits:
    """Cac gioi han rui ro co the cau hinh cho bot."""

    max_position_pct: float
    max_daily_loss_pct: float


class RiskManager:
    """Quyet dinh tin hieu co duoc bien thanh order hay khong."""

    def __init__(self, limits: RiskLimits, starting_equity: float) -> None:
        """Luu gioi han rui ro va von ban dau de tinh kich thuoc lenh."""
        self.limits = limits
        self.starting_equity = starting_equity

    def build_order(
        self,
        signal: Signal,
        tick: MarketTick,
        cash: float,
        current_position: float,
    ) -> Order | None:
        """Tao order tu signal neu khong vi pham gioi han tien/vi the."""
        if signal.action == SignalAction.HOLD:
            return None

        # Moi lenh chi duoc dung toi da mot phan tram von ban dau.
        max_notional = self.starting_equity * self.limits.max_position_pct
        quantity = round(max_notional / tick.price, 8)

        # Lenh mua chi hop le khi broker dang co du tien mat.
        if signal.action == SignalAction.BUY and cash >= quantity * tick.price:
            return Order(symbol=tick.symbol, side=Side.BUY, quantity=quantity, price=tick.price)

        # Lenh ban chi hop le khi dang co vi the de ban.
        if signal.action == SignalAction.SELL and current_position > 0:
            return Order(
                symbol=tick.symbol,
                side=Side.SELL,
                quantity=min(quantity, current_position),
                price=tick.price,
            )

        return None
