CREATE TABLE payouts (
    payout_id INTEGER PRIMARY KEY AUTOINCREMENT,
    merchant_id TEXT NOT NULL REFERENCES merchants (merchant_id),
    settlement_date TEXT NOT NULL,
    gross_paise INTEGER NOT NULL,
    fee_paise INTEGER NOT NULL,
    net_paise INTEGER NOT NULL
);

CREATE INDEX idx_payouts_settlement_date ON payouts (settlement_date);
