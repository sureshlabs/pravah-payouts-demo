import pytest

from app import db
from app.merchants import Merchant, add_merchant


@pytest.fixture
def conn():
    conn = db.connect()
    db.apply_migrations(conn)
    add_merchant(conn, Merchant("m_001", "Asha Kirana", "Bengaluru", "active", "50100012345678", "PVHB0000123"))
    add_merchant(conn, Merchant("m_002", "Zaika Cloud Kitchen", "Pune", "active", "50100087654321", "PVHB0000456"))
    add_merchant(conn, Merchant("m_003", "Closed Store", "Pune", "suspended", "50100011112222", "PVHB0000789"))
    yield conn
    conn.close()
