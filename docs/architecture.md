# 1) Full architecture overview

## System context
- **Tenant-facing developer platform** with orgs/projects/API keys.
- **End-user identity plane** for enrollment and voice auth.
- **Risk + audit plane** for compliance and incident triage.
- **Workflow plane** for conversational high-trust submissions.

## Runtime components
1. **API Gateway (FastAPI)**: REST endpoints, validation, auth middleware, rate limiting.
2. **Voice Service Layer**: STT adapter, biometric adapter, liveness adapter, audio preprocessing.
3. **OTP Service**: 4-digit PIN generation, expiry, retry limits, SMS adapter.
4. **Workflow Engine**: conversational question progression + structured output.
5. **Storage**:
   - Postgres for tenant/user/auth/workflow records.
   - Redis for throttling, ephemeral OTP/challenges, queue state.
   - S3-compatible blob storage for encrypted audio samples.
6. **Background workers (Celery)** for audio processing, notifications, and analytics jobs.

## Security posture (MVP vs production)
- ✅ Implemented in MVP: API key hashing pattern, challenge IDs, random phrases, basic lockout/ratelimiting, audit endpoints.
- ⚠️ Placeholder in MVP: replay detection model, true biometric model, SIEM integration, HSM-backed secrets.

---

# 2) Folder structure

```txt
backend/
  app/
    api/v1/endpoints/
    core/
    middleware/
    schemas/
    services/
  alembic/versions/
  tests/
frontend-dashboard/
demo-app/
sdk-js/
docs/
infra/
scripts/
```

---

# 3) Database schema

Primary entities:
- organizations, developer_users, projects, api_keys
- end_users, user_contact_methods, voice_enrollments, voice_samples, voiceprints
- auth_attempts, otp_challenges, risk_flags, devices
- workflow_sessions, workflow_messages, workflow_submissions
- audit_logs, usage_records

Each table includes UUID-like IDs, organization foreign key where relevant, timestamps, and soft-delete columns.

---

# 4) Backend implementation

FastAPI v1 endpoints implemented for:
- Developer register/login, projects, api-keys, usage
- End-user create + enrollment lifecycle
- Prompted voice auth + quick auth + PIN send/verify
- Conversational loan workflow start/message/summary/submit/confirm
- Audit/risk listing endpoints

Voice stack is intentionally modular with provider interfaces and mock providers for deterministic local tests.

---

# 5) Frontend dashboard

React/Next scaffold with overview cards and navigation sections for:
Overview, Projects, API Keys, End Users, Auth Attempts, Workflow Submissions, Audit Logs, Settings.

---

# 6) Demo frontend app

Demo flow index with screens for enrollment, standard login, quick login, conversational submission, and developer playground.

---

# 7) JavaScript SDK

TypeScript SDK methods for all main endpoints:
- enrollment lifecycle
- prompted/quick voice auth
- PIN send/verify
- workflow start/message/summary/submit/confirm

---

# 8) Documentation

- This architecture spec
- API reference (`docs/api.md`)
- Security notes (`docs/security.md`)
- Roadmap + limitations (`docs/roadmap.md`)

---

# 9) Docker setup

`infra/docker-compose.yml` launches API, Postgres, Redis, dashboard, and demo services.

---

# 10) Local run instructions

See root `README.md` for Docker and local commands.
