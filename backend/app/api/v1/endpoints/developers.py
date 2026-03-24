import secrets
from fastapi import APIRouter, HTTPException, Request

from app.schemas.developer import DeveloperLoginRequest, DeveloperRegisterRequest, TokenResponse

router = APIRouter(prefix="/developers")
_DEVS: dict[str, dict] = {}


@router.post("/register", response_model=TokenResponse)
def register(payload: DeveloperRegisterRequest, request: Request) -> TokenResponse:
    if payload.email in _DEVS:
        raise HTTPException(status_code=409, detail="developer already exists")
    _DEVS[payload.email] = payload.model_dump()
    return TokenResponse(access_token=f"dev_{secrets.token_urlsafe(24)}")


@router.post("/login", response_model=TokenResponse)
def login(payload: DeveloperLoginRequest) -> TokenResponse:
    found = _DEVS.get(payload.email)
    if not found or found["password"] != payload.password:
        raise HTTPException(status_code=401, detail="invalid credentials")
    return TokenResponse(access_token=f"dev_{secrets.token_urlsafe(24)}")
