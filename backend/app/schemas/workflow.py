from pydantic import BaseModel


class WorkflowStartRequest(BaseModel):
    user_id: str


class WorkflowMessageRequest(BaseModel):
    session_id: str
    message: str


class WorkflowSubmitRequest(BaseModel):
    session_id: str


class WorkflowConfirmCodeRequest(BaseModel):
    session_id: str
    code: str
