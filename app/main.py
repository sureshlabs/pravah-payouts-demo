import sqlite3

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel

from app import db
from app.auth.api_keys import require_api_key
from app.fees import compute_fee
from app.merchants import list_active_merchants, mask_account


class FeeQuoteRequest(BaseModel):
    amount_paise: int
    method: str


def get_conn(request: Request) -> sqlite3.Connection:
    return request.app.state.conn


def create_app(conn: sqlite3.Connection | None = None) -> FastAPI:
    app = FastAPI(title="Pravah Payouts Demo")
    if conn is None:
        conn = db.connect()
        db.apply_migrations(conn)
    app.state.conn = conn

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/fees/quote")
    def fee_quote(body: FeeQuoteRequest):
        try:
            fee = compute_fee(body.amount_paise, body.method)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        return {
            "amount_paise": fee.amount_paise,
            "mdr_paise": fee.mdr_paise,
            "gst_paise": fee.gst_paise,
            "net_paise": fee.net_paise,
        }

    @app.get("/merchants", dependencies=[Depends(require_api_key)])
    def merchants(conn: sqlite3.Connection = Depends(get_conn)):
        return [
            {
                "merchant_id": m.merchant_id,
                "name": m.name,
                "city": m.city,
                "bank_account": mask_account(m.bank_account),
            }
            for m in list_active_merchants(conn)
        ]

    return app


app = create_app()
