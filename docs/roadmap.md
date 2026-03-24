# MVP limitations and roadmap

## Current limitations
- Mock voice biometrics and mock STT.
- Simplified workflow state model.
- No production billing/metering pipeline.

## Recommended production replacements
- STT: Deepgram, Google Speech, Azure Speech via provider adapter.
- Voice biometric: in-house embedding service or vendor SDK behind adapter.
- OTP: Twilio Verify or equivalent with delivery receipts.
- Risk: dedicated rules engine + feature store.

## Stretch goals
- Webhooks
- Admin roles
- Usage analytics charts
- Typed/spoken PIN dual-mode fallback
