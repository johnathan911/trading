from dataclasses import dataclass
from enum import StrEnum


class Side(StrEnum):
    """Huong cua order gui den broker."""

    BUY = "buy"
    SELL = "sell"


class SignalAction(StrEnum):
    """Hanh dong ma strategy de xuat cho engine."""

    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"


@dataclass(frozen=True)
class MarketTick:
    """Mot diem du lieu gia cua mot symbol."""

    symbol: str
    price: float


@dataclass(frozen=True)
class Signal:
    """Tin hieu giao dich do strategy tao ra."""

    symbol: str
    action: SignalAction
    confidence: float = 1.0


@dataclass(frozen=True)
class Order:
    """Lenh da duoc risk manager chap nhan de gui den broker."""

    symbol: str
    side: Side
    quantity: float
    price: float


@dataclass(frozen=True)
class Fill:
    """Ket qua khop lenh tu broker."""

    order: Order
    fee: float = 0.0
