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
    created = client.post("/api/passports", json={"owner_id": "u", "preferences": {"denied_fields": ["home_address"]}}).json()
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
    created = client.post("/api/passports", json={"owner_id": "u", "preferences": {}}).json()
    pid = created["id"]
    client.headers.update({"X-Passport-Token": created["passport_token"]})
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

def test_approved_consent_can_be_revoked_and_is_audited(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    created = client.post("/api/passports", json={"owner_id": "u", "preferences": {}}).json()
    pid = created["id"]
    client.headers.update({"X-Passport-Token": created["passport_token"]})
    inspection = client.post("/api/inspect", json={
        "passport_id": pid, "destination": "EventConnect", "purpose": "registration",
        "requested_fields": ["email"],
    }).json()
    approved = client.post("/api/consents", json={
        "passport_id": pid, "inspection_id": inspection["inspection_id"],
        "destination": "EventConnect", "purpose": "registration",
        "approved_fields": ["email"], "decision": "approve",
    }).json()

    revoked = client.post(f"/api/consents/{approved['id']}/revoke")
    assert revoked.status_code == 200
    assert revoked.json() == {"id": approved["id"], "status": "revoked"}

    repeated = client.post(f"/api/consents/{approved['id']}/revoke")
    assert repeated.status_code == 409

    history = client.get(f"/api/passports/{pid}/history").json()
    assert any(
        event["type"] == "consent.revoked"
        and event["details"]["consent_id"] == approved["id"]
        for event in history["events"]
    )
