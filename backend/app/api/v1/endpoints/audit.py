from fastapi import APIRouter

router = APIRouter()


@router.get("/audit/events")
def audit_events() -> list[dict]:
    return [
        {"event": "auth.voice.verify", "result": "success", "ip": "127.0.0.1", "risk": "low"},
        {"event": "workflow.loan.submit", "result": "submitted", "ip": "127.0.0.1", "risk": "medium"},
    ]


@router.get("/auth/attempts")
def auth_attempts() -> list[dict]:
    return [{"identifier": "demo-user", "mode": "quick", "status": "failed_voice_match", "confidence": 0.81}]


@router.get("/risk/flags")
def risk_flags() -> list[dict]:
    return [{"type": "repeat_failures", "count": 4, "scope": "identifier:demo-user"}]
