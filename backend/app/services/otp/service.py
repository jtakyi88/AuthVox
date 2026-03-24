from dataclasses import dataclass
from datetime import datetime, timedelta, UTC

from app.core.config import settings
from app.services.security import generate_otp_pin


@dataclass
class OTPChallenge:
    challenge_id: str
    pin: str
    expires_at: datetime
    attempts: int = 0


class OTPService:
    """In-memory OTP store for MVP; replace with Redis/Postgres in production."""

    def __init__(self) -> None:
        self._store: dict[str, OTPChallenge] = {}

    def create(self, challenge_id: str) -> str:
        pin = generate_otp_pin()
        self._store[challenge_id] = OTPChallenge(
            challenge_id=challenge_id,
            pin=pin,
            expires_at=datetime.now(UTC) + timedelta(seconds=settings.otp_ttl_seconds),
        )
        return pin

    def verify(self, challenge_id: str, pin: str) -> bool:
        challenge = self._store.get(challenge_id)
        if not challenge:
            return False
        if datetime.now(UTC) > challenge.expires_at:
            return False
        challenge.attempts += 1
        if challenge.attempts > 5:
            return False
        return challenge.pin == pin


otp_service = OTPService()
