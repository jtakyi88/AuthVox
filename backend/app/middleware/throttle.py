from collections import defaultdict
from time import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


class ThrottleMiddleware(BaseHTTPMiddleware):
    """Simple in-memory throttle for MVP; replace with Redis sliding window in production."""

    _hits: dict[str, list[float]] = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        ip = request.client.host if request.client else "unknown"
        now = time()
        window_start = now - 60
        self._hits[ip] = [t for t in self._hits[ip] if t > window_start]

        if len(self._hits[ip]) > 120:
            return JSONResponse(status_code=429, content={"detail": "Too many requests"})

        self._hits[ip].append(now)
        return await call_next(request)
