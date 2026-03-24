from fastapi import APIRouter

from app.schemas.workflow import (
    WorkflowConfirmCodeRequest,
    WorkflowMessageRequest,
    WorkflowStartRequest,
    WorkflowSubmitRequest,
)
from app.services.workflows.loan import loan_workflow_service

router = APIRouter(prefix="/workflows/loan")


@router.post("/start")
def start(payload: WorkflowStartRequest) -> dict:
    session = loan_workflow_service.start(payload.user_id)
    return {"session_id": session.session_id, "assistant": "Hi! I can help with your loan request. What is your full legal name?"}


@router.post("/message")
def message(payload: WorkflowMessageRequest) -> dict:
    return loan_workflow_service.message(payload.session_id, payload.message)


@router.post("/summary")
def summary(session_id: str) -> dict:
    return loan_workflow_service.summary(session_id)


@router.post("/submit")
def submit(payload: WorkflowSubmitRequest) -> dict:
    code = loan_workflow_service.submit(payload.session_id)
    return {"status": "confirmation_required", "code": code}


@router.post("/confirm-code")
def confirm_code(payload: WorkflowConfirmCodeRequest) -> dict:
    ok = loan_workflow_service.confirm_code(payload.session_id, payload.code)
    return {"status": "submitted" if ok else "invalid_code"}
