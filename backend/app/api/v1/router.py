from fastapi import APIRouter

from app.api.v1 import endpoints

api_router = APIRouter()

api_router.include_router(endpoints.developers.router, tags=["developers"])
api_router.include_router(endpoints.projects.router, tags=["projects"])
api_router.include_router(endpoints.users.router, tags=["users"])
api_router.include_router(endpoints.auth.router, tags=["auth"])
api_router.include_router(endpoints.workflows.router, tags=["workflows"])
api_router.include_router(endpoints.audit.router, tags=["audit"])
