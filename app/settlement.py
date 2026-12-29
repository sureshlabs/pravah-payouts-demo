from dataclasses import dataclass
from datetime import date, timedelta

from app.fees import compute_fee


@dataclass(frozen=True)
class Transaction:
    merchant_id: str
    amount_paise: int
    method: str
    txn_date: date


@dataclass(frozen=True)
class Payout:
    merchant_id: str
    settlement_date: date
    gross_paise: int
    fee_paise: int

    @property
    def net_paise(self) -> int:
        return self.gross_paise - self.fee_paise


def settlement_date(txn_date: date) -> date:
    settle = txn_date + timedelta(days=1)
    while settle.weekday() >= 5:
        settle += timedelta(days=1)
    return settle


def build_payouts(transactions: list[Transaction]) -> list[Payout]:
    totals: dict[tuple[str, date], list[int]] = {}
    for txn in transactions:
        key = (txn.merchant_id, settlement_date(txn.txn_date))
        gross_fee = totals.setdefault(key, [0, 0])
        gross_fee[0] += txn.amount_paise
        gross_fee[1] += compute_fee(txn.amount_paise, txn.method).total_fee_paise
    return [
        Payout(merchant_id=merchant_id, settlement_date=settle, gross_paise=gross, fee_paise=fee)
        for (merchant_id, settle), (gross, fee) in sorted(totals.items())
    ]
