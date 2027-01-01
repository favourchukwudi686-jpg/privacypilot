from __future__ import annotations

import os
import sqlite3
import json
import uuid
import secrets
import hashlib
import hmac
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

APP_NAME = "PrivacyPilot"
DB_PATH = Path(os.getenv("PRIVACYPILOT_DB", "data/privacypilot.sqlite3"))
API_KEY = os.getenv("PRIVACYPILOT_API_KEY", "")

app = FastAPI(
    title=APP_NAME,
    description="Privacy preference, data-minimisation, and explicit-consent API.",
    version="0.1.0",
)

PUBLIC_ROOT = Path(__file__).resolve().parent.parent

app.mount("/runtime", StaticFiles(directory=PUBLIC_ROOT / "runtime"), name="runtime")
app.mount("/web", StaticFiles(directory=PUBLIC_ROOT / "web"), name="web")

@app.middleware("http")
async def public_agent_artifact_cors(request: Request, call_next):
    public_paths = {"/agent-manifest.json", "/privacy_pilot.network.json", "/links.json"}
    if request.url.path in public_paths and request.method == "OPTIONS":
        return JSONResponse({}, headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Max-Age": "86400",
        })
    response = await call_next(request)
    if request.url.path in public_paths:
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Cache-Control"] = "public, max-age=300"
    return response


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(PUBLIC_ROOT / "web" / "index.html")


@app.get("/agent-manifest.json", include_in_schema=False)
def public_agent_manifest() -> FileResponse:
    return FileResponse(PUBLIC_ROOT / "agent-manifest.json", media_type="application/json")


@app.get("/privacy_pilot.network.json", include_in_schema=False)
def public_agent_network() -> FileResponse:
    return FileResponse(PUBLIC_ROOT / "privacy_pilot.network.json", media_type="application/json")


@app.get("/links.json", include_in_schema=False)
def public_agent_links() -> FileResponse:
    return FileResponse(PUBLIC_ROOT / "links.json", media_type="application/json")



def now() -> datetime:
    return datetime.now(timezone.utc)


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def init_db() -> None:
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS passports (
            id TEXT PRIMARY KEY,
            owner_id TEXT NOT NULL,
            token_hash TEXT,
            preferences_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS consents (
            id TEXT PRIMARY KEY,
            passport_id TEXT NOT NULL REFERENCES passports(id),
            destination TEXT NOT NULL,
            purpose TEXT NOT NULL,
            fields_json TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('approved','rejected','revoked')),
            expires_at TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS audit_events (
            id TEXT PRIMARY KEY,
            passport_id TEXT,
            event_type TEXT NOT NULL,
            details_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        """)
        # Safe additive migration for databases created before per-passport credentials.
        columns = {row["name"] for row in db.execute("PRAGMA table_info(passports)").fetchall()}
        if "token_hash" not in columns:
            db.execute("ALTER TABLE passports ADD COLUMN token_hash TEXT")


@app.on_event("startup")
def startup() -> None:
    init_db()


def require_api_key(x_api_key: str | None) -> None:
    # Configure a key in production. Local development may run without one.
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def require_passport_token(db: sqlite3.Connection, passport_id: str, token: str | None) -> None:
    row = db.execute("SELECT token_hash FROM passports WHERE id=?", (passport_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Passport not found")
    stored = row["token_hash"]
    if not token or not stored or not hmac.compare_digest(stored, token_digest(token)):
        raise HTTPException(status_code=403, detail="Valid passport credential required")


def audit(db: sqlite3.Connection, passport_id: str | None, event_type: str, details: dict[str, Any]) -> str:
    event_id = str(uuid.uuid4())
    db.execute(
        "INSERT INTO audit_events(id,passport_id,event_type,details_json,created_at) VALUES(?,?,?,?,?)",
        (event_id, passport_id, event_type, json.dumps(details), now().isoformat()),
    )
    return event_id


class PassportCreate(BaseModel):
    owner_id: str = Field(min_length=1, max_length=128)
    preferences: dict[str, Any] = Field(default_factory=dict)


class PassportUpdate(BaseModel):
    preferences: dict[str, Any]


class DataRequest(BaseModel):
    passport_id: str
    destination: str = Field(min_length=1, max_length=512)
    purpose: str = Field(min_length=1, max_length=512)
    requested_fields: list[str] = Field(min_length=1, max_length=100)


class ConsentDecision(BaseModel):
    passport_id: str
    inspection_id: str
    destination: str
    purpose: str
    approved_fields: list[str] = Field(default_factory=list)
    decision: str = Field(pattern="^(approve|reject)$")
    expires_in_minutes: int = Field(default=30, ge=1, le=1440)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": APP_NAME}


@app.post("/api/passports", status_code=201)
def create_passport(payload: PassportCreate, x_api_key: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    passport_id = str(uuid.uuid4())
    passport_token = secrets.token_urlsafe(32)
    timestamp = now().isoformat()
    with connect() as db:
        db.execute(
            "INSERT INTO passports(id,owner_id,token_hash,preferences_json,created_at,updated_at) VALUES(?,?,?,?,?,?)",
            (passport_id, payload.owner_id, token_digest(passport_token), json.dumps(payload.preferences), timestamp, timestamp),
        )
        audit(db, passport_id, "passport.created", {"owner_id": payload.owner_id})
    return {"id": passport_id, "owner_id": payload.owner_id, "passport_token": passport_token, "preferences": payload.preferences, "created_at": timestamp}


@app.get("/api/passports/{passport_id}")
def get_passport(passport_id: str, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    with connect() as db:
        require_passport_token(db, passport_id, x_passport_token)
        row = db.execute("SELECT * FROM passports WHERE id=?", (passport_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Passport not found")
    return {"id": row["id"], "owner_id": row["owner_id"], "preferences": json.loads(row["preferences_json"]), "created_at": row["created_at"], "updated_at": row["updated_at"]}


@app.put("/api/passports/{passport_id}")
def update_passport(passport_id: str, payload: PassportUpdate, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    timestamp = now().isoformat()
    with connect() as db:
        require_passport_token(db, passport_id, x_passport_token)
        row = db.execute("SELECT id FROM passports WHERE id=?", (passport_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Passport not found")
        db.execute("UPDATE passports SET preferences_json=?,updated_at=? WHERE id=?", (json.dumps(payload.preferences), timestamp, passport_id))
        audit(db, passport_id, "passport.updated", {"preference_keys": sorted(payload.preferences.keys())})
    return {"id": passport_id, "preferences": payload.preferences, "updated_at": timestamp}


def minimise(requested: list[str], preferences: dict[str, Any]) -> list[str]:
    # Explicit allow-list takes precedence. Otherwise deny fields listed as sensitive.
    allowed = preferences.get("allowed_fields")
    if isinstance(allowed, list):
        allow_set = {str(x) for x in allowed}
        return [field for field in requested if field in allow_set]
    denied = preferences.get("denied_fields", [])
    denied_set = {str(x) for x in denied} if isinstance(denied, list) else set()
    return [field for field in requested if field not in denied_set]


@app.post("/api/inspect")
def inspect_request(payload: DataRequest, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    with connect() as db:
        require_passport_token(db, payload.passport_id, x_passport_token)
        row = db.execute("SELECT preferences_json FROM passports WHERE id=?", (payload.passport_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Passport not found")
        preferences = json.loads(row["preferences_json"])
        minimal = minimise(payload.requested_fields, preferences)
        removed = [field for field in payload.requested_fields if field not in minimal]
        inspection_id = audit(db, payload.passport_id, "request.inspected", {
            "destination": payload.destination, "purpose": payload.purpose,
            "requested_fields": payload.requested_fields, "recommended_fields": minimal,
        })
    return {
        "inspection_id": inspection_id,
        "passport_id": payload.passport_id,
        "destination": payload.destination,
        "purpose": payload.purpose,
        "requested_fields": payload.requested_fields,
        "recommended_fields": minimal,
        "excluded_fields": removed,
        "requires_user_approval": True,
        "transmitted": False,
    }


@app.post("/api/consents", status_code=201)
def decide_consent(payload: ConsentDecision, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    consent_id = str(uuid.uuid4())
    timestamp = now()
    status = "approved" if payload.decision == "approve" else "rejected"
    with connect() as db:
        require_passport_token(db, payload.passport_id, x_passport_token)
        passport = db.execute("SELECT id FROM passports WHERE id=?", (payload.passport_id,)).fetchone()
        if passport is None:
            raise HTTPException(status_code=404, detail="Passport not found")
        if status == "approved":
            # Bind approval to the exact inspection, not merely the most recent request.
            inspection = db.execute(
                "SELECT details_json,created_at FROM audit_events WHERE id=? AND passport_id=? AND event_type='request.inspected'",
                (payload.inspection_id, payload.passport_id),
            ).fetchone()
            if inspection is None:
                raise HTTPException(status_code=409, detail="A valid inspection is required before approval")
            inspected_at = datetime.fromisoformat(inspection["created_at"])
            if now() - inspected_at > timedelta(minutes=10):
                raise HTTPException(status_code=409, detail="Inspection expired; inspect the request again")
            details = json.loads(inspection["details_json"])
            if details.get("destination") != payload.destination or details.get("purpose") != payload.purpose:
                raise HTTPException(status_code=409, detail="Consent must match the exact inspected destination and purpose")
            if len(payload.approved_fields) != len(set(payload.approved_fields)):
                raise HTTPException(status_code=400, detail="Duplicate approved fields are not allowed")
            recommended = set(details.get("recommended_fields", []))
            if not set(payload.approved_fields).issubset(recommended):
                raise HTTPException(status_code=400, detail="Approved fields exceed the recommended minimum")
        expires = timestamp + timedelta(minutes=payload.expires_in_minutes)
        db.execute(
            "INSERT INTO consents(id,passport_id,destination,purpose,fields_json,status,expires_at,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)",
            (consent_id, payload.passport_id, payload.destination, payload.purpose,
             json.dumps(payload.approved_fields if status == "approved" else []), status,
             expires.isoformat(), timestamp.isoformat(), timestamp.isoformat()),
        )
        audit(db, payload.passport_id, "consent." + status, {
            "consent_id": consent_id, "destination": payload.destination,
            "purpose": payload.purpose, "fields": payload.approved_fields if status == "approved" else [],
            "expires_at": expires.isoformat(),
        })
    return {"id": consent_id, "status": status, "destination": payload.destination,
            "purpose": payload.purpose, "approved_fields": payload.approved_fields if status == "approved" else [],
            "expires_at": expires.isoformat()}


@app.post("/api/consents/{consent_id}/revoke")
def revoke_consent(consent_id: str, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, str]:
    require_api_key(x_api_key)
    timestamp = now().isoformat()
    with connect() as db:
        row = db.execute("SELECT passport_id,status FROM consents WHERE id=?", (consent_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Consent not found")
        require_passport_token(db, row["passport_id"], x_passport_token)
        if row["status"] != "approved":
            raise HTTPException(status_code=409, detail="Only approved consent can be revoked")
        db.execute("UPDATE consents SET status='revoked',updated_at=? WHERE id=?", (timestamp, consent_id))
        audit(db, row["passport_id"], "consent.revoked", {"consent_id": consent_id})
    return {"id": consent_id, "status": "revoked"}


@app.get("/api/passports/{passport_id}/history")
def consent_history(passport_id: str, x_api_key: str | None = Header(default=None), x_passport_token: str | None = Header(default=None)) -> dict[str, Any]:
    require_api_key(x_api_key)
    with connect() as db:
        require_passport_token(db, passport_id, x_passport_token)
        exists = db.execute("SELECT id FROM passports WHERE id=?", (passport_id,)).fetchone()
        if exists is None:
            raise HTTPException(status_code=404, detail="Passport not found")
        rows = db.execute("SELECT * FROM audit_events WHERE passport_id=? ORDER BY created_at DESC", (passport_id,)).fetchall()
    return {"passport_id": passport_id, "events": [
        {"id": r["id"], "type": r["event_type"], "details": json.loads(r["details_json"]), "created_at": r["created_at"]}
        for r in rows
    ]}


@app.get("/.well-known/agent.json")
def agent_manifest() -> dict[str, Any]:
    return {
        "name": "PrivacyPilot",
        "description": "A privacy-preserving agent service for inspecting data requests and enforcing explicit user consent.",
        "url": os.getenv("PUBLIC_BASE_URL", ""),
        "version": "0.1.0",
        "capabilities": ["privacy.request.inspect", "privacy.consent.record", "privacy.consent.revoke"],
        "endpoints": {"health": "/health", "inspect": "/api/inspect", "consents": "/api/consents"},
        "policy": {"requires_user_approval_before_data_transfer": True, "automatic_data_transfer": False},
    }


@app.get("/.well-known/agent-network.json")
def agent_network() -> dict[str, Any]:
    return {
        "name": "PrivacyPilot",
        "version": "0.1.0",
        "agents": [{"id": "privacy-pilot", "name": "PrivacyPilot", "manifest": "/.well-known/agent.json"}],
        "communication": {"external_peer_contact_requires_explicit_user_approval": True},
    }
