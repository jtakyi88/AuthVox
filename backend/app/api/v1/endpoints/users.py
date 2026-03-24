import secrets
from fastapi import APIRouter, HTTPException

from app.schemas.user import (
    CreateEndUserRequest,
    EndUserResponse,
    EnrollmentCompleteRequest,
    EnrollmentStartResponse,
    EnrollmentUploadRequest,
)
from app.services.voice.service import voice_service

router = APIRouter()
_USERS: dict[str, dict] = {}
_ENROLLMENTS: dict[str, dict] = {}


@router.post("/users", response_model=EndUserResponse)
def create_user(payload: CreateEndUserRequest) -> EndUserResponse:
    user_id = f"usr_{secrets.token_hex(8)}"
    user = {
        "id": user_id,
        "external_user_id": payload.external_user_id,
        "phone": payload.phone,
        "email": payload.email,
        "enrollment_status": "not_enrolled",
    }
    _USERS[user_id] = user
    return EndUserResponse(**user)


@router.post("/users/{user_id}/enrollment/start", response_model=EnrollmentStartResponse)
def start_enrollment(user_id: str) -> EnrollmentStartResponse:
    if user_id not in _USERS:
        raise HTTPException(status_code=404, detail="user not found")
    enrollment_id = f"enr_{secrets.token_hex(8)}"
    _ENROLLMENTS[enrollment_id] = {"user_id": user_id, "samples": [], "phrases": voice_service.random_enrollment_phrases(3)}
    return EnrollmentStartResponse(enrollment_id=enrollment_id, phrases=_ENROLLMENTS[enrollment_id]["phrases"])


@router.post("/users/{user_id}/enrollment/upload")
def upload_enrollment(user_id: str, payload: EnrollmentUploadRequest) -> dict:
    enr = _ENROLLMENTS.get(payload.enrollment_id)
    if not enr or enr["user_id"] != user_id:
        raise HTTPException(status_code=404, detail="enrollment not found")
    enr["samples"].append({"idx": payload.phrase_index, "phrase": payload.expected_phrase})
    return {"status": "sample_recorded", "samples_count": len(enr["samples"])}


@router.post("/users/{user_id}/enrollment/complete")
def complete_enrollment(user_id: str, payload: EnrollmentCompleteRequest) -> dict:
    enr = _ENROLLMENTS.get(payload.enrollment_id)
    if not enr:
        raise HTTPException(status_code=404, detail="enrollment not found")
    if len(enr["samples"]) < 3:
        return {"status": "failed", "reason": "need_at_least_3_samples"}
    _USERS[user_id]["enrollment_status"] = "enrolled"
    return {"status": "completed", "confidence": 0.91}


@router.get("/users/{user_id}", response_model=EndUserResponse)
def get_user(user_id: str) -> EndUserResponse:
    user = _USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return EndUserResponse(**user)
