from datetime import datetime
from pydantic import BaseModel


class APIResponse(BaseModel):
    message: str
    request_id: str | None = None


class TimestampedModel(BaseModel):
    created_at: datetime
    updated_at: datetime
