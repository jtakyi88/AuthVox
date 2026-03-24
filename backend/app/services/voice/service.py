import base64
import random

from app.core.config import settings
from app.services.voice.providers import MockBiometricProvider, MockLivenessProvider, MockSTTProvider

PHRASE_BANK = [
    "Blue river under silver moon",
    "Calm winds carry quiet confidence",
    "Security begins with a human voice",
    "Trust grows with every clear word",
    "My identity is verified by voice",
]


class VoiceService:
    def __init__(self) -> None:
        self.stt = MockSTTProvider()
        self.bio = MockBiometricProvider()
        self.liveness = MockLivenessProvider()

    def random_phrase(self) -> str:
        return random.choice(PHRASE_BANK)

    def random_enrollment_phrases(self, count: int = 3) -> list[str]:
        return random.sample(PHRASE_BANK, k=min(count, len(PHRASE_BANK)))

    def verify_prompted(self, user_id: str, expected_phrase: str, audio_b64: str) -> dict:
        audio_bytes = base64.b64decode(audio_b64.encode("utf-8"))
        stt = self.stt.transcribe(audio_bytes)
        live_ok, live_score = self.liveness.check(audio_bytes)
        voice_result = self.bio.verify(user_id, audio_bytes)

        phrase_match = stt.confidence > 0.85  # TODO: replace with lexical match scoring
        if not phrase_match:
            return {"status": "failed_phrase_match", "confidence": stt.confidence}
        if not live_ok:
            return {"status": "suspected_replay", "confidence": live_score}
        if not voice_result.matched:
            return {"status": "failed_voice_match", "confidence": voice_result.confidence}
        if voice_result.confidence < settings.voice_match_threshold:
            return {"status": "low_confidence", "confidence": voice_result.confidence}

        return {"status": "success", "confidence": voice_result.confidence, "next_step": "pin_required"}

    def verify_quick(self, user_id: str, audio_b64: str) -> dict:
        audio_bytes = base64.b64decode(audio_b64.encode("utf-8"))
        live_ok, live_score = self.liveness.check(audio_bytes)
        voice_result = self.bio.verify(user_id, audio_bytes)

        if not live_ok:
            return {"status": "suspected_replay", "confidence": live_score}
        if voice_result.confidence < settings.quick_voice_match_threshold:
            return {"status": "challenge_required", "confidence": voice_result.confidence}
        return {"status": "success", "confidence": voice_result.confidence, "next_step": "pin_required"}


voice_service = VoiceService()
