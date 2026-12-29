from app.merchants import (
    get_merchant,
    list_active_merchants,
    mask_account,
    merchants_by_city,
)


def test_get_merchant(conn):
    merchant = get_merchant(conn, "m_001")
    assert merchant.name == "Asha Kirana"
    assert merchant.city == "Bengaluru"


def test_get_unknown_merchant_returns_none(conn):
    assert get_merchant(conn, "m_404") is None


def test_list_active_excludes_suspended(conn):
    assert [m.merchant_id for m in list_active_merchants(conn)] == ["m_001", "m_002"]


def test_mask_account_keeps_last_four():
    assert mask_account("50100012345678") == "**********5678"


def test_merchants_by_city(conn):
    assert [m.merchant_id for m in merchants_by_city(conn, "Bengaluru")] == ["m_001"]


def test_merchants_by_city_ignores_case_and_spaces(conn):
    assert [m.merchant_id for m in merchants_by_city(conn, "  pune ")] == ["m_002"]


def test_merchants_by_city_excludes_suspended(conn):
    assert "m_003" not in [m.merchant_id for m in merchants_by_city(conn, "Pune")]


def test_merchants_by_city_unknown_city_is_empty(conn):
    assert merchants_by_city(conn, "Mysuru") == []
