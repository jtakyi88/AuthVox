# Human-centered voice authentication platform (MVP)

Production-minded API-first MVP for passwordless voice authentication with PIN step-up, plus conversational high-trust workflows.

## Monorepo layout

- `backend/` FastAPI API, domain services, tests, migrations.
- `frontend-dashboard/` Next.js-style React dashboard scaffold.
- `demo-app/` End-user demo flows.
- `sdk-js/` TypeScript SDK for third-party integrators.
- `docs/` Architecture, API, security, roadmap.
- `infra/` Docker, compose, environment examples.

## MVP status and honesty notes

This repository contains a **real architecture and working API skeleton** with mocked biometric providers for local development.

### Implemented
- Multi-tenant developer auth and API-key model scaffolding.
- End-user enrollment, standard voice auth, quick auth, PIN send/verify, and conversational workflow endpoints.
- Pluggable speech-to-text, biometric, liveness, and SMS abstractions.
- Security middleware for tenant isolation, API-key auth, request IDs, and basic throttling.
- PostgreSQL schema migration for core entities.
- SDK methods for all major flows.
- Dashboard + demo UI scaffolds with core screens.

### Explicit placeholders (not production-hardened)
- Voice biometric matching currently uses simulated confidence scores.
- Liveness/replay checks are stubbed and return deterministic mock results.
- SMS delivery defaults to a logger provider (Twilio adapter scaffold included).
- Risk engine uses basic heuristics; no external IP reputation data.

## Quickstart

```bash
cp infra/.env.example .env
cd infra
docker compose up --build
```

Services:
- API: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Dashboard: `http://localhost:3001`
- Demo app: `http://localhost:3002`

## Local development (without Docker)

Backend:
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

SDK build:
```bash
cd sdk-js
npm install
npm run build
```

## Seed data

Run:
```bash
python scripts/seed_demo_data.py
```

## Testing

```bash
cd backend
pytest -q
```

See `docs/` for architecture, API, and security guidance.
