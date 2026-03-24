# API Reference (MVP)

Base URL: `/api/v1`

## Developer / Tenant
- `POST /developers/register`
- `POST /developers/login`
- `POST /projects`
- `GET /projects`
- `POST /api-keys`
- `GET /usage`

## End User Enrollment
- `POST /users`
- `POST /users/{id}/enrollment/start`
- `POST /users/{id}/enrollment/upload`
- `POST /users/{id}/enrollment/complete`
- `GET /users/{id}`

## Voice Authentication
- `POST /auth/voice/start`
- `POST /auth/voice/verify`
- `POST /auth/quick/start`
- `POST /auth/quick/verify`
- `POST /auth/pin/send`
- `POST /auth/pin/verify`

## Conversational Workflow
- `POST /workflows/loan/start`
- `POST /workflows/loan/message`
- `POST /workflows/loan/summary`
- `POST /workflows/loan/submit`
- `POST /workflows/loan/confirm-code`

## Admin / Audit
- `GET /audit/events`
- `GET /auth/attempts`
- `GET /risk/flags`
