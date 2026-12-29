# pravah-payouts-demo

A small payouts service for a fictional payments company. It calculates merchant fees,
settles transactions on T+1 and builds the payout file sent to partner banks.

All companies, merchants, keys and figures here are fictional.

## Layout

| Path | What it does |
|---|---|
| `app/fees.py` | MDR and GST calculation in integer paise |
| `app/settlement.py` | T+1 settlement dates and per-merchant payouts |
| `app/payout_file.py` | CSV payout file for partner banks |
| `app/merchants.py` | Merchant queries (SQLite) |
| `app/auth/` | API key hashing and verification |
| `app/main.py` | FastAPI endpoints |
| `migrations/` | Database schema, applied in file-name order |
| `docs/` | Runbooks |

## Run

```bash
uv venv --python 3.12
uv pip install -r requirements.txt -r requirements-dev.txt
uv run pytest -q
uv run ruff check .
uv run uvicorn app.main:app --reload
```

## Money rules

- All amounts are integers in paise. Floats are never used for money.
- Fees round half up to the nearest paisa.
- Settlement is T+1, skipping Saturdays and Sundays.
