# AutoTrader

Project Python khung để xây app tự động giao dịch. Mặc định chỉ chạy paper trading để tránh gửi lệnh thật khi chưa có kiểm soát rủi ro, logging và kiểm thử đầy đủ.

## Cài đặt

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

## Chạy thử

```powershell
autotrader run --symbol BTCUSDT
autotrader backtest --symbol BTCUSDT
```

## Test

```powershell
pytest
```

## Cấu trúc

- `src/autotrader/engine.py`: vòng chạy chính nhận tín hiệu và gửi order.
- `src/autotrader/strategies/`: nơi đặt strategy.
- `src/autotrader/brokers/`: adapter broker, hiện có paper broker.
- `src/autotrader/risk.py`: kiểm soát sizing và drawdown.
- `src/autotrader/backtest.py`: chạy thử strategy trên dữ liệu demo.
- `src/autotrader/config.py`: cấu hình qua `.env`.
- Project tránh dependency binary ở runtime để dễ chạy trên Windows có policy chặt.

## Lưu ý

Đây là scaffold kỹ thuật, không phải lời khuyên đầu tư. Trước khi kết nối broker thật, cần thêm authentication an toàn, idempotency cho order, logging/audit, backtest nghiêm túc, rate limit, retry policy và circuit breaker.
