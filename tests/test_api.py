import pytest
from fastapi.testclient import TestClient

from app.auth.api_keys import API_KEY_HASHES_ENV, hash_api_key
from app.main import create_app

KEY = "unit-test-key-not-a-real-credential"


@pytest.fixture
def client(conn, monkeypatch):
    monkeypatch.setenv(API_KEY_HASHES_ENV, hash_api_key(KEY))
    return TestClient(create_app(conn))


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_fee_quote(client):
    resp = client.post("/fees/quote", json={"amount_paise": 13_111, "method": "credit_card"})
    assert resp.status_code == 200
    assert resp.json()["mdr_paise"] == 236
    assert resp.json()["net_paise"] == 13_111 - 278


def test_fee_quote_rejects_unknown_method(client):
    resp = client.post("/fees/quote", json={"amount_paise": 1_000, "method": "cheque"})
    assert resp.status_code == 422


def test_merchants_requires_api_key(client):
    assert client.get("/merchants").status_code == 401


def test_merchants_lists_active_with_masked_account(client):
    resp = client.get("/merchants", headers={"X-API-Key": KEY})
    assert resp.status_code == 200
    assert [m["merchant_id"] for m in resp.json()] == ["m_001", "m_002"]
    assert resp.json()[0]["bank_account"] == "**********5678"
