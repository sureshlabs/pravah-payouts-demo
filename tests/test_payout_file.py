from datetime import date

import pytest

from app.payout_file import build_payout_file, format_inr
from app.settlement import Payout

BANK = {"m_001": ("50100012345678", "PVHB0000123")}


@pytest.mark.parametrize(
    ("paise", "expected"),
    [(0, "0.00"), (5, "0.05"), (150, "1.50"), (2_283_300, "22833.00")],
)
def test_format_inr(paise, expected):
    assert format_inr(paise) == expected


def test_payout_file_rows():
    payout = Payout("m_001", date(2026, 12, 9), gross_paise=23_111, fee_paise=278)
    lines = build_payout_file([payout], BANK).splitlines()
    assert lines[0] == "merchant_id,bank_account,ifsc,amount_inr,settlement_date"
    assert lines[1] == "m_001,50100012345678,PVHB0000123,228.33,2026-12-09"


def test_zero_net_payout_is_skipped():
    payout = Payout("m_001", date(2026, 12, 9), gross_paise=100, fee_paise=100)
    assert build_payout_file([payout], BANK).splitlines() == [
        "merchant_id,bank_account,ifsc,amount_inr,settlement_date"
    ]


def test_missing_bank_details_raises():
    payout = Payout("m_999", date(2026, 12, 9), gross_paise=1_000, fee_paise=0)
    with pytest.raises(KeyError, match="m_999"):
        build_payout_file([payout], BANK)
