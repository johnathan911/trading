import typer
from rich.console import Console

from autotrader.backtest import run_backtest
from autotrader.brokers.paper import PaperBroker
from autotrader.config import settings
from autotrader.data import demo_ticks
from autotrader.engine import TradingEngine
from autotrader.risk import RiskLimits, RiskManager
from autotrader.strategies.moving_average import MovingAverageCrossStrategy

app = typer.Typer(no_args_is_help=True)


def _risk_limits() -> RiskLimits:
    """Tao object gioi han rui ro tu cau hinh hien tai."""
    return RiskLimits(
        max_position_pct=settings.max_position_pct,
        max_daily_loss_pct=settings.max_daily_loss_pct,
    )


@app.command()
def run(symbol: str = typer.Option("BTCUSDT", help="Trading symbol to simulate.")) -> None:
    """Chay trading engine voi du lieu demo va paper broker."""
    console = Console()
    broker = PaperBroker(starting_cash=settings.starting_cash)
    strategy = MovingAverageCrossStrategy()
    risk_manager = RiskManager(limits=_risk_limits(), starting_equity=settings.starting_cash)

    engine = TradingEngine(
        broker=broker,
        strategy=strategy,
        risk_manager=risk_manager,
        console=console,
    )
    engine.run(demo_ticks(symbol))
    console.print(f"Cash: {broker.cash():.2f}")
    console.print(f"Position {symbol}: {broker.position(symbol):.8f}")


@app.command()
def backtest(symbol: str = typer.Option("BTCUSDT", help="Trading symbol to backtest.")) -> None:
    """Chay backtest nhanh tren chuoi gia demo va in ket qua cuoi cung."""
    ticks = list(demo_ticks(symbol))
    result = run_backtest(
        symbol=symbol,
        ticks=ticks,
        strategy=MovingAverageCrossStrategy(),
        starting_cash=settings.starting_cash,
        limits=_risk_limits(),
    )
    console = Console()
    console.print(f"Final cash: {result.final_cash:.2f}")
    console.print(f"Final position: {result.final_position:.8f}")
    console.print(f"Last price: {result.last_price:.2f}")
    console.print(f"Equity: {result.equity:.2f}")


if __name__ == "__main__":
    app()
