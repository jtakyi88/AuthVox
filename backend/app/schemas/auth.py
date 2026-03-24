from pydantic import BaseModel, Field


class VoiceStartRequest(BaseModel):
    identifier: str


class VoiceStartResponse(BaseModel):
    challenge_id: str
    phrase: str


class VoiceVerifyRequest(BaseModel):
    challenge_id: str
    audio_b64: str


class QuickStartResponse(BaseModel):
    challenge_id: str
    prompt: str = "Please speak naturally for 5-10 seconds."


class PinSendRequest(BaseModel):
    challenge_id: str


class PinVerifyRequest(BaseModel):
    challenge_id: str
    pin: str = Field(pattern=r"^\d{4}$")


class AuthResultResponse(BaseModel):
    status: str
    confidence: float | None = None
    next_step: str | None = None
    token: str | None = None
