import hashlib
import hmac
import os

from fastapi import Header, HTTPException

API_KEY_HASHES_ENV = "PAYOUTS_API_KEY_SHA256"


def hash_api_key(api_key: str) -> str:
    return hashlib.sha256(api_key.encode()).hexdigest()


def allowed_hashes() -> list[str]:
    raw = os.environ.get(API_KEY_HASHES_ENV, "")
    return [h.strip().lower() for h in raw.split(",") if h.strip()]


def verify_api_key(api_key: str, hashes: list[str]) -> bool:
    if not api_key:
        return False
    candidate = hash_api_key(api_key)
    matches = [hmac.compare_digest(candidate, known) for known in hashes]
    return any(matches)


def require_api_key(x_api_key: str = Header(default="")) -> None:
    if not verify_api_key(x_api_key, allowed_hashes()):
        raise HTTPException(status_code=401, detail="invalid or missing API key")
