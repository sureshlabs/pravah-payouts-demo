from datetime import date

from app.settlement import Transaction, build_payouts, settlement_date


def test_weekday_settles_next_day():
    # Tuesday -> Wednesday
    assert settlement_date(date(2026, 12, 8)) == date(2026, 12, 9)


def test_friday_settles_on_monday():
    assert settlement_date(date(2026, 12, 11)) == date(2026, 12, 14)


def test_saturday_settles_on_monday():
    assert settlement_date(date(2026, 12, 12)) == date(2026, 12, 14)


def test_payouts_group_by_merchant():
    day = date(2026, 12, 8)
    payouts = build_payouts(
        [
            Transaction("m_001", 10_000, "upi", day),
            Transaction("m_002", 100_000, "debit_card", day),
            Transaction("m_001", 13_111, "credit_card", day),
        ]
    )
    assert [p.merchant_id for p in payouts] == ["m_001", "m_002"]
    assert payouts[0].gross_paise == 23_111
    assert payouts[0].fee_paise == 278
    assert payouts[0].net_paise == 22_833
    assert payouts[1].fee_paise == 1_062


def test_payouts_split_by_settlement_date():
    payouts = build_payouts(
        [
            Transaction("m_001", 10_000, "upi", date(2026, 12, 8)),
            Transaction("m_001", 20_000, "upi", date(2026, 12, 9)),
        ]
    )
    assert [(p.settlement_date, p.gross_paise) for p in payouts] == [
        (date(2026, 12, 9), 10_000),
        (date(2026, 12, 10), 20_000),
    ]


def test_no_transactions_gives_no_payouts():
    assert build_payouts([]) == []
