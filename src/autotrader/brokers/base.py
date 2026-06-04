from abc import ABC, abstractmethod

from autotrader.models import Fill, Order


class Broker(ABC):
    """Interface chung cho broker that va broker gia lap."""

    @abstractmethod
    def place_order(self, order: Order) -> Fill:
        """Gui order den broker va tra ve ket qua khop lenh."""
        raise NotImplementedError

    @abstractmethod
    def cash(self) -> float:
        """Tra ve so du tien mat hien tai."""
        raise NotImplementedError

    @abstractmethod
    def position(self, symbol: str) -> float:
        """Tra ve khoi luong vi the hien co cua mot symbol."""
        raise NotImplementedError
