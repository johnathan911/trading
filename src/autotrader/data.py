from collections.abc import Iterator

from autotrader.models import MarketTick


def demo_ticks(symbol: str) -> Iterator[MarketTick]:
    """Tao luong gia demo de test bot ma khong can ket noi san giao dich."""
    prices = [100, 101, 102, 101, 103, 105, 104, 102, 101, 99, 98]
    for price in prices:
        yield MarketTick(symbol=symbol, price=float(price))
