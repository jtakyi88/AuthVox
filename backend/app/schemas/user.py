from pydantic import BaseModel, Field


class CreateEndUserRequest(BaseModel):
    external_user_id: str = Field(min_length=1, max_length=128)
    phone: str | None = None
    email: str | None = None


class EnrollmentStartResponse(BaseModel):
    enrollment_id: str
    phrases: list[str]


class EnrollmentUploadRequest(BaseModel):
    enrollment_id: str
    phrase_index: int
    audio_b64: str
    expected_phrase: str


class EnrollmentCompleteRequest(BaseModel):
    enrollment_id: str


class EndUserResponse(BaseModel):
    id: str
    external_user_id: str
    enrollment_status: str
