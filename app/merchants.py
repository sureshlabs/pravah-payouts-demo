import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Merchant:
    merchant_id: str
    name: str
    city: str
    status: str
    bank_account: str
    ifsc: str


COLUMNS = "merchant_id, name, city, status, bank_account, ifsc"


def add_merchant(conn: sqlite3.Connection, merchant: Merchant) -> None:
    conn.execute(
        f"INSERT INTO merchants ({COLUMNS}) VALUES (?, ?, ?, ?, ?, ?)",
        (
            merchant.merchant_id,
            merchant.name,
            merchant.city,
            merchant.status,
            merchant.bank_account,
            merchant.ifsc,
        ),
    )
    conn.commit()


def get_merchant(conn: sqlite3.Connection, merchant_id: str) -> Merchant | None:
    row = conn.execute(
        f"SELECT {COLUMNS} FROM merchants WHERE merchant_id = ?", (merchant_id,)
    ).fetchone()
    return Merchant(**dict(row)) if row else None


def list_active_merchants(conn: sqlite3.Connection) -> list[Merchant]:
    rows = conn.execute(
        f"SELECT {COLUMNS} FROM merchants WHERE status = 'active' ORDER BY name"
    ).fetchall()
    return [Merchant(**dict(row)) for row in rows]


def merchants_by_city(conn: sqlite3.Connection, city: str) -> list[Merchant]:
    rows = conn.execute(
        f"SELECT {COLUMNS} FROM merchants "
        "WHERE city = ? COLLATE NOCASE AND status = 'active' ORDER BY name",
        (city.strip(),),
    ).fetchall()
    return [Merchant(**dict(row)) for row in rows]


def mask_account(bank_account: str) -> str:
    return "*" * max(len(bank_account) - 4, 0) + bank_account[-4:]
