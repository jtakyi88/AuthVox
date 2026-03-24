# Security Notes

## Implemented in MVP
- Random challenge phrases and unique challenge IDs.
- OTP PIN TTL and attempt limits.
- API key hashing helper.
- Basic in-memory per-IP throttling.
- CORS middleware and request IDs.

## Placeholder / hardening backlog
- Replace in-memory stores with Redis/Postgres.
- Encrypt sensitive columns (pgcrypto or application envelope encryption).
- Signed, short-lived audio URLs for retrieval.
- Robust replay/liveness model and anomaly scoring.
- WAF, SIEM streaming, and IP reputation feeds.
- RBAC enforcement and enterprise SSO.
