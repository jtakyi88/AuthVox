from dataclasses import dataclass
import random


@dataclass
class STTResult:
    transcript: str
    confidence: float


@dataclass
class VoiceMatchResult:
    matched: bool
    confidence: float
    reason: str


class SpeechToTextProvider:
    def transcribe(self, audio_bytes: bytes) -> STTResult:
        raise NotImplementedError


class BiometricProvider:
    def verify(self, user_id: str, audio_bytes: bytes) -> VoiceMatchResult:
        raise NotImplementedError


class LivenessProvider:
    def check(self, audio_bytes: bytes) -> tuple[bool, float]:
        raise NotImplementedError


class MockSTTProvider(SpeechToTextProvider):
    def transcribe(self, audio_bytes: bytes) -> STTResult:
        return STTResult(transcript="simulated transcript", confidence=0.96)


class MockBiometricProvider(BiometricProvider):
    def verify(self, user_id: str, audio_bytes: bytes) -> VoiceMatchResult:
        conf = round(random.uniform(0.78, 0.98), 3)
        return VoiceMatchResult(matched=conf >= 0.84, confidence=conf, reason="simulated")


class MockLivenessProvider(LivenessProvider):
    def check(self, audio_bytes: bytes) -> tuple[bool, float]:
        score = round(random.uniform(0.8, 0.99), 3)
        return score >= 0.85, score
