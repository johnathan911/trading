import os
from dataclasses import dataclass
from pathlib import Path


def _load_env_file(path: Path = Path(".env")) -> None:
    """Doc file .env don gian va dua cac bien vao os.environ neu chua ton tai."""
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _float_env(name: str, default: float) -> float:
    """Lay bien moi truong dang so thuc, neu khong co thi dung gia tri mac dinh."""
    value = os.getenv(name)
    return default if value is None else float(value)


@dataclass(frozen=True)
class Settings:
    """Tap hop cau hinh chinh cua app, duoc nap mot lan khi khoi dong."""

    app_env: str = "development"
    broker: str = "paper"
    starting_cash: float = 10_000.0
    max_position_pct: float = 0.20
    max_daily_loss_pct: float = 0.03


_load_env_file()

# Bien settings dung chung cho toan project.
settings = Settings(
    app_env=os.getenv("APP_ENV", "development"),
    broker=os.getenv("BROKER", "paper"),
    starting_cash=_float_env("STARTING_CASH", 10_000.0),
    max_position_pct=_float_env("MAX_POSITION_PCT", 0.20),
    max_daily_loss_pct=_float_env("MAX_DAILY_LOSS_PCT", 0.03),
)
