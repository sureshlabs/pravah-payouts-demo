import csv
import io

from app.settlement import Payout

HEADER = ["merchant_id", "bank_account", "ifsc", "amount_inr", "settlement_date"]


def format_inr(paise: int) -> str:
    return f"{paise // 100}.{paise % 100:02d}"


def build_payout_file(payouts: list[Payout], bank_details: dict[str, tuple[str, str]]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(HEADER)
    for payout in payouts:
        if payout.net_paise <= 0:
            continue
        if payout.merchant_id not in bank_details:
            raise KeyError(f"no bank details for merchant {payout.merchant_id}")
        account, ifsc = bank_details[payout.merchant_id]
        writer.writerow(
            [
                payout.merchant_id,
                account,
                ifsc,
                format_inr(payout.net_paise),
                payout.settlement_date.isoformat(),
            ]
        )
    return out.getvalue()
