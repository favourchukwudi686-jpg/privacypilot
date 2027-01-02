import importlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient


def make_client(tmp_path, monkeypatch):
    import app.main as main
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.sqlite3")
    monkeypatch.setattr(main, "API_KEY", "")
    main.init_db()
    return TestClient(main.app)


def test_inspection_recommends_minimum_and_never_transmits(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    passport = client.post("/api/passports", json={
        "owner_id": "test-user",
        "preferences": {"denied_fields": ["home_address", "phone_number"]},
    })
    assert passport.status_code == 201
    pid = passport.json()["id"]
    client.headers.update({"X-Passport-Token": passport.json()["passport_token"]})

    result = client.post("/api/inspect", json={
        "passport_id": pid,
        "destination": "EventConnect",
        "purpose": "event registration",
        "requested_fields": ["full_name", "email", "phone_number", "home_address"],
    })
    assert result.status_code == 200
    assert result.json()["recommended_fields"] == ["full_name", "email"]
    assert result.json()["transmitted"] is False
    assert result.json()["requires_user_approval"] is True


def test_approval_must_match_inspection_and_minimum(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    created = client.post("/api/passports", json={"owner_id": "u", "preferences": {}}).json()
    pid = created["id"]
    client.headers.update({"X-Passport-Token": created["passport_token"]})
    inspection = client.post("/api/inspect", json={
        "passport_id": pid, "destination": "EventConnect", "purpose": "registration",
        "requested_fields": ["email", "home_address"],
    }).json()
    too_much = client.post("/api/consents", json={
        "passport_id": pid, "inspection_id": inspection["inspection_id"], "destination": "EventConnect", "purpose": "registration",
        "approved_fields": ["email", "home_address"], "decision": "approve",
    })
    assert too_much.status_code == 400

    approved = client.post("/api/consents", json={
        "passport_id": pid, "inspection_id": inspection["inspection_id"], "destination": "EventConnect", "purpose": "registration",
        "approved_fields": ["email"], "decision": "approve",
    })
    assert approved.status_code == 201
    assert approved.json()["status"] == "approved"


def test_rejection_records_no_fields(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    created = client.post("/api/passports", json={"owner_id": "u", "preferences": {}}).json()
    pid = created["id"]
    client.headers.update({"X-Passport-Token": created["passport_token"]})
    inspection = client.post("/api/inspect", json={
        "passport_id": pid, "destination": "EventConnect", "purpose": "registration",
        "requested_fields": ["email"],
    }).json()
    result = client.post("/api/consents", json={
        "passport_id": pid, "inspection_id": inspection["inspection_id"], "destination": "EventConnect", "purpose": "registration",
        "approved_fields": ["email"], "decision": "reject",
    })
    assert result.status_code == 201
    assert result.json()["status"] == "rejected"
    assert result.json()["approved_fields"] == []


def test_manifest_is_public_and_declares_consent_boundary(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    manifest = client.get("/.well-known/agent.json")
    assert manifest.status_code == 200
    assert manifest.json()["policy"]["automatic_data_transfer"] is False


def test_consent_cannot_reuse_another_inspection(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    pid = client.post("/api/passports", json={"owner_id": "u", "preferences": {}}).json()["id"]
    first = client.post("/api/inspect", json={
        "passport_id": pid, "destination": "EventConnect", "purpose": "registration",
        "requested_fields": ["email"],
    }).json()
    second = client.post("/api/inspect", json={
        "passport_id": pid, "destination": "OtherSite", "purpose": "newsletter",
        "requested_fields": ["email"],
    }).json()
    attempt = client.post("/api/consents", json={
        "passport_id": pid, "inspection_id": first["inspection_id"],
        "destination": "OtherSite", "purpose": "newsletter",
        "approved_fields": ["email"], "decision": "approve",
    })
    assert attempt.status_code == 409
    assert second["inspection_id"] != first["inspection_id"]



def test_passport_credentials_isolate_accounts(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    first = client.post("/api/passports", json={"owner_id": "first", "preferences": {}}).json()
    second = client.post("/api/passports", json={"owner_id": "second", "preferences": {}}).json()

    client.headers.update({"X-Passport-Token": first["passport_token"]})
    assert client.get(f"/api/passports/{first['id']}").status_code == 200
    assert client.get(f"/api/passports/{second['id']}").status_code == 403
    assert client.put(f"/api/passports/{second['id']}", json={"preferences": {"allowed_fields": ["email"]}}).status_code == 403
    assert client.get(f"/api/passports/{second['id']}/history").status_code == 403
    assert client.post("/api/inspect", json={
        "passport_id": second["id"], "destination": "Example", "purpose": "test",
        "requested_fields": ["email"],
    }).status_code == 403


def test_consent_revocation_requires_owning_passport_token(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    first = client.post("/api/passports", json={"owner_id": "first", "preferences": {}}).json()
    second = client.post("/api/passports", json={"owner_id": "second", "preferences": {}}).json()
    client.headers.update({"X-Passport-Token": first["passport_token"]})
    inspection = client.post("/api/inspect", json={
        "passport_id": first["id"], "destination": "Example", "purpose": "test",
        "requested_fields": ["email"],
    }).json()
    consent = client.post("/api/consents", json={
        "passport_id": first["id"], "inspection_id": inspection["inspection_id"],
        "destination": "Example", "purpose": "test", "approved_fields": ["email"],
        "decision": "approve",
    }).json()

    client.headers.update({"X-Passport-Token": second["passport_token"]})
    assert client.post(f"/api/consents/{consent['id']}/revoke").status_code == 403
    client.headers.update({"X-Passport-Token": first["passport_token"]})
    assert client.post(f"/api/consents/{consent['id']}/revoke").json()["status"] == "revoked"


def test_agent_run_uses_provider_and_persists_audit(tmp_path, monkeypatch):
    import app.main as main

    client = make_client(tmp_path, monkeypatch)
    created = client.post("/api/passports", json={"owner_id": "agent-user", "preferences": {}}).json()
    client.headers.update({"X-Passport-Token": created["passport_token"]})
    monkeypatch.setattr(main, "API_KEY", "")
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")

    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {"output_text": "A real mocked provider response."}

    calls = []

    def fake_post(url, **kwargs):
        calls.append((url, kwargs))
        return FakeResponse()

    monkeypatch.setattr(main.httpx, "post", fake_post)
    result = client.post("/api/agent/run", json={
        "passport_id": created["id"], "task": "Help me plan a secure workflow."
    })
    assert result.status_code == 201
    assert result.json()["output"] == "A real mocked provider response."
    assert result.json()["external_actions_performed"] is False
    assert calls and calls[0][0] == "https://api.openai.com/v1/responses"

    history = client.get(f"/api/passports/{created['id']}/history").json()["events"]
    assert any(event["type"] == "agent.run.completed" for event in history)


def test_agent_run_rejects_wrong_passport_credential(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    first = client.post("/api/passports", json={"owner_id": "first", "preferences": {}}).json()
    second = client.post("/api/passports", json={"owner_id": "second", "preferences": {}}).json()
    client.headers.update({"X-Passport-Token": first["passport_token"]})
    assert client.post("/api/agent/run", json={
        "passport_id": second["id"], "task": "This must not run."
    }).status_code == 403
