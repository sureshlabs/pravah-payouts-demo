from app.auth.api_keys import API_KEY_HASHES_ENV, allowed_hashes, hash_api_key, verify_api_key

KEY = "unit-test-key-not-a-real-credential"


def test_hash_is_sha256_hex():
    assert len(hash_api_key(KEY)) == 64
    assert hash_api_key(KEY) == hash_api_key(KEY)


def test_correct_key_is_accepted():
    assert verify_api_key(KEY, [hash_api_key(KEY)])


def test_wrong_key_is_rejected():
    assert not verify_api_key("something-else", [hash_api_key(KEY)])


def test_empty_key_is_rejected():
    assert not verify_api_key("", [hash_api_key("")])


def test_allowed_hashes_reads_comma_separated_env(monkeypatch):
    monkeypatch.setenv(API_KEY_HASHES_ENV, " ABC , def ,")
    assert allowed_hashes() == ["abc", "def"]
