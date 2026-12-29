import pytest

from app.fees import apply_bps, compute_fee


def test_upi_has_no_fee():
    fee = compute_fee(50_000, "upi")
    assert fee.mdr_paise == 0
    assert fee.gst_paise == 0
    assert fee.net_paise == 50_000


def test_credit_card_mdr_rounds_half_up():
    # 13,111 paise x 1.80% = 235.998 paise -> 236 paise, GST 18% of 236 = 42.48 -> 42
    fee = compute_fee(13_111, "credit_card")
    assert fee.mdr_paise == 236
    assert fee.gst_paise == 42
    assert fee.total_fee_paise == 278


def test_netbanking_exact_half_rounds_up():
    # 125 paise x 1.20% = 1.5 paise -> 2 paise
    assert compute_fee(125, "netbanking").mdr_paise == 2


def test_debit_card_net_amount():
    # 1,00,000 paise x 0.90% = 900 paise, GST 162 paise
    fee = compute_fee(100_000, "debit_card")
    assert fee.net_paise == 100_000 - 900 - 162


def test_apply_bps_rounds_down_below_half():
    # 111 paise x 1.20% = 1.332 paise -> 1 paise
    assert apply_bps(111, 120) == 1


def test_unknown_method_is_rejected():
    with pytest.raises(ValueError, match="unknown payment method"):
        compute_fee(1_000, "cheque")


@pytest.mark.parametrize("amount", [0, -100])
def test_non_positive_amount_is_rejected(amount):
    with pytest.raises(ValueError, match="must be positive"):
        compute_fee(amount, "upi")
