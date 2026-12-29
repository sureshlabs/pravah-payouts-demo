from dataclasses import dataclass

MDR_BPS = {
    "upi": 0,
    "debit_card": 90,
    "netbanking": 120,
    "credit_card": 180,
}
GST_BPS = 1800


@dataclass(frozen=True)
class FeeBreakdown:
    amount_paise: int
    mdr_paise: int
    gst_paise: int

    @property
    def total_fee_paise(self) -> int:
        return self.mdr_paise + self.gst_paise

    @property
    def net_paise(self) -> int:
        return self.amount_paise - self.total_fee_paise


def apply_bps(amount_paise: int, bps: int) -> int:
    return (amount_paise * bps + 5_000) // 10_000


def compute_fee(amount_paise: int, method: str) -> FeeBreakdown:
    if amount_paise <= 0:
        raise ValueError("amount_paise must be positive")
    if method not in MDR_BPS:
        raise ValueError(f"unknown payment method: {method}")
    mdr = apply_bps(amount_paise, MDR_BPS[method])
    return FeeBreakdown(amount_paise=amount_paise, mdr_paise=mdr, gst_paise=apply_bps(mdr, GST_BPS))
