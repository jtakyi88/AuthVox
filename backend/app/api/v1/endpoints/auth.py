import secrets
from fastapi import APIRouter, HTTPException

from app.schemas.auth import (
    AuthResultResponse,
    PinSendRequest,
    PinVerifyRequest,
    QuickStartResponse,
    VoiceStartRequest,
    VoiceStartResponse,
    VoiceVerifyRequest,
)
from app.services.otp.service import otp_service
from app.services.voice.service import voice_service

router = APIRouter(prefix="/auth")
_CHALLENGES: dict[str, dict] = {}


@router.post("/voice/start", response_model=VoiceStartResponse)
def voice_start(payload: VoiceStartRequest) -> VoiceStartResponse:
    challenge_id = f"chl_{secrets.token_hex(8)}"
    phrase = voice_service.random_phrase()
    _CHALLENGES[challenge_id] = {"identifier": payload.identifier, "mode": "voice", "phrase": phrase}
    return VoiceStartResponse(challenge_id=challenge_id, phrase=phrase)


@router.post("/voice/verify", response_model=AuthResultResponse)
def voice_verify(payload: VoiceVerifyRequest) -> AuthResultResponse:
    challenge = _CHALLENGES.get(payload.challenge_id)
    if not challenge:
        raise HTTPException(status_code=404, detail="challenge not found")
    result = voice_service.verify_prompted(challenge["identifier"], challenge["phrase"], payload.audio_b64)
    return AuthResultResponse(**result)


@router.post("/quick/start", response_model=QuickStartResponse)
def quick_start(payload: VoiceStartRequest) -> QuickStartResponse:
    challenge_id = f"chl_{secrets.token_hex(8)}"
    _CHALLENGES[challenge_id] = {"identifier": payload.identifier, "mode": "quick"}
    return QuickStartResponse(challenge_id=challenge_id)


@router.post("/quick/verify", response_model=AuthResultResponse)
def quick_verify(payload: VoiceVerifyRequest) -> AuthResultResponse:
    challenge = _CHALLENGES.get(payload.challenge_id)
    if not challenge:
        raise HTTPException(status_code=404, detail="challenge not found")
    result = voice_service.verify_quick(challenge["identifier"], payload.audio_b64)
    return AuthResultResponse(**result)


@router.post("/pin/send")
def pin_send(payload: PinSendRequest) -> dict:
    pin = otp_service.create(payload.challenge_id)
    return {"status": "sent", "channel": "sms_placeholder", "pin_debug_only": pin}


@router.post("/pin/verify", response_model=AuthResultResponse)
def pin_verify(payload: PinVerifyRequest) -> AuthResultResponse:
    if not otp_service.verify(payload.challenge_id, payload.pin):
        return AuthResultResponse(status="failed", next_step="retry_pin")
    return AuthResultResponse(status="success", token=f"sess_{secrets.token_urlsafe(24)}")
