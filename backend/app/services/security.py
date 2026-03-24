import hashlib
import secrets


def hash_api_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()


def generate_api_key() -> tuple[str, str]:
    raw = f"avx_{secrets.token_urlsafe(24)}"
    return raw, hash_api_key(raw)


def generate_otp_pin() -> str:
    return f"{secrets.randbelow(10000):04d}"
