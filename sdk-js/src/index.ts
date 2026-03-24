export type AuthVoxClientConfig = {
  baseUrl: string;
  apiKey: string;
};

export class AuthVoxClient {
  constructor(private config: AuthVoxClientConfig) {}

  private async request<T>(path: string, method = 'GET', body?: unknown): Promise<T> {
    const response = await fetch(`${this.config.baseUrl}${path}`, {
      method,
      headers: {
        'Content-Type': 'application/json',
        'x-api-key': this.config.apiKey,
      },
      body: body ? JSON.stringify(body) : undefined,
    });

    if (!response.ok) {
      throw new Error(`AuthVox SDK error ${response.status}`);
    }
    return response.json() as Promise<T>;
  }

  createUser(payload: { external_user_id: string; phone?: string; email?: string }) {
    return this.request('/api/v1/users', 'POST', payload);
  }

  startEnrollment(userId: string) {
    return this.request(`/api/v1/users/${userId}/enrollment/start`, 'POST');
  }

  uploadEnrollmentSample(userId: string, payload: { enrollment_id: string; phrase_index: number; audio_b64: string; expected_phrase: string }) {
    return this.request(`/api/v1/users/${userId}/enrollment/upload`, 'POST', payload);
  }

  completeEnrollment(userId: string, enrollment_id: string) {
    return this.request(`/api/v1/users/${userId}/enrollment/complete`, 'POST', { enrollment_id });
  }

  startVoiceAuth(identifier: string) {
    return this.request('/api/v1/auth/voice/start', 'POST', { identifier });
  }

  verifyVoice(challenge_id: string, audio_b64: string) {
    return this.request('/api/v1/auth/voice/verify', 'POST', { challenge_id, audio_b64 });
  }

  startQuickAuth(identifier: string) {
    return this.request('/api/v1/auth/quick/start', 'POST', { identifier });
  }

  verifyQuick(challenge_id: string, audio_b64: string) {
    return this.request('/api/v1/auth/quick/verify', 'POST', { challenge_id, audio_b64 });
  }

  sendPin(challenge_id: string) {
    return this.request('/api/v1/auth/pin/send', 'POST', { challenge_id });
  }

  verifyPin(challenge_id: string, pin: string) {
    return this.request('/api/v1/auth/pin/verify', 'POST', { challenge_id, pin });
  }

  startLoanWorkflow(user_id: string) {
    return this.request('/api/v1/workflows/loan/start', 'POST', { user_id });
  }

  sendLoanMessage(session_id: string, message: string) {
    return this.request('/api/v1/workflows/loan/message', 'POST', { session_id, message });
  }

  getLoanSummary(session_id: string) {
    return this.request(`/api/v1/workflows/loan/summary?session_id=${session_id}`, 'POST');
  }

  submitLoan(session_id: string) {
    return this.request('/api/v1/workflows/loan/submit', 'POST', { session_id });
  }

  confirmLoanCode(session_id: string, code: string) {
    return this.request('/api/v1/workflows/loan/confirm-code', 'POST', { session_id, code });
  }
}
