import secrets
from fastapi import APIRouter

from app.services.security import generate_api_key

router = APIRouter()
_PROJECTS: list[dict] = []


@router.post("/projects")
def create_project(name: str) -> dict:
    project = {"id": f"prj_{secrets.token_hex(6)}", "name": name}
    _PROJECTS.append(project)
    return project


@router.get("/projects")
def list_projects() -> list[dict]:
    return _PROJECTS


@router.post("/api-keys")
def create_api_key(project_id: str) -> dict:
    raw, hashed = generate_api_key()
    return {"project_id": project_id, "key_preview": raw[:12], "key_hashed": hashed}


@router.get("/usage")
def usage() -> dict:
    return {"requests_today": 1342, "voice_verifications": 367, "workflow_submissions": 19}
