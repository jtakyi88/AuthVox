from fastapi.testclient import TestClient

from app.main import app


def test_health():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_voice_and_pin_flow():
    client = TestClient(app)

    start = client.post("/api/v1/auth/voice/start", json={"identifier": "demo@example.com"})
    challenge_id = start.json()["challenge_id"]

    fake_audio = "c2FtcGxl"  # base64('sample')
    verify = client.post("/api/v1/auth/voice/verify", json={"challenge_id": challenge_id, "audio_b64": fake_audio})
    assert verify.status_code == 200

    sent = client.post("/api/v1/auth/pin/send", json={"challenge_id": challenge_id})
    pin = sent.json()["pin_debug_only"]

    ok = client.post("/api/v1/auth/pin/verify", json={"challenge_id": challenge_id, "pin": pin})
    assert ok.status_code == 200
    assert ok.json()["status"] == "success"
