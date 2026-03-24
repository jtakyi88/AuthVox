from dataclasses import dataclass, field
import secrets

REQUIRED_FIELDS = [
    "full_name",
    "amount_requested",
    "purpose",
    "monthly_income",
    "employment_status",
    "repayment_preference",
]

PROMPTS = {
    "full_name": "What is your full legal name?",
    "amount_requested": "How much would you like to request?",
    "purpose": "What is the primary purpose of this loan?",
    "monthly_income": "What is your monthly income before tax?",
    "employment_status": "What is your current employment status?",
    "repayment_preference": "Do you prefer weekly, bi-weekly, or monthly repayment?",
}


@dataclass
class LoanSession:
    session_id: str
    user_id: str
    fields: dict[str, str] = field(default_factory=dict)
    submitted: bool = False
    confirm_code: str | None = None


class LoanWorkflowService:
    def __init__(self) -> None:
        self._sessions: dict[str, LoanSession] = {}

    def start(self, user_id: str) -> LoanSession:
        session_id = f"wf_{secrets.token_hex(8)}"
        sess = LoanSession(session_id=session_id, user_id=user_id)
        self._sessions[session_id] = sess
        return sess

    def message(self, session_id: str, message: str) -> dict:
        sess = self._sessions[session_id]
        next_field = next((f for f in REQUIRED_FIELDS if f not in sess.fields), None)
        if next_field:
            sess.fields[next_field] = message
        pending = [f for f in REQUIRED_FIELDS if f not in sess.fields]
        if pending:
            return {"assistant": PROMPTS[pending[0]], "pending_fields": pending}
        return {"assistant": "Thanks — I have enough details. Ask for summary when ready.", "pending_fields": []}

    def summary(self, session_id: str) -> dict:
        sess = self._sessions[session_id]
        return {"session_id": session_id, "summary": sess.fields, "ready_to_submit": all(k in sess.fields for k in REQUIRED_FIELDS)}

    def submit(self, session_id: str) -> str:
        sess = self._sessions[session_id]
        code = f"{secrets.randbelow(10000):04d}"
        sess.confirm_code = code
        return code

    def confirm_code(self, session_id: str, code: str) -> bool:
        sess = self._sessions[session_id]
        if sess.confirm_code == code:
            sess.submitted = True
            return True
        return False


loan_workflow_service = LoanWorkflowService()
