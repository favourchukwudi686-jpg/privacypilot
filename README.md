# PrivacyPilot

PrivacyPilot is a privacy-preference and explicit-consent service for agentic web interactions.

## Current foundation

- Persistent SQLite privacy passports and audit history.
- Request inspection with allow-list / deny-list data minimisation.
- Consent decisions scoped to destination, purpose, fields, and expiry.
- Revocation endpoint.
- Public agent discovery manifests at `/.well-known/agent.json` and `/.well-known/agent-network.json`.
- Automated API tests and a Railway-ready Dockerfile.

## Run locally

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Run tests with:

```bash
pytest -q
```

## API safety boundary

Inspection never sends data. Consent is recorded separately and approval must match the latest inspected destination and purpose. Approval cannot include fields outside the recommended minimum. External data transfer and peer-agent messaging are not implemented in this foundation and must not be represented as available until separately implemented and tested.

## Configuration

- `PRIVACYPILOT_DB`: SQLite file path (default: `data/privacypilot.sqlite3`).
- `PRIVACYPILOT_API_KEY`: optional shared API key; set it for non-local use.
- `PUBLIC_BASE_URL`: public deployment URL used in the agent manifest.

## Important limitations

This is the first backend foundation, not a finished product. Before production use it needs end-user authentication and ownership isolation, hardened secret management, rate limiting, database migrations, stronger consent-token verification, browser integration, real peer-agent transport, conformance testing, and a deployed HTTPS environment. SQLite is suitable for the initial development stage; production persistence should be reviewed before launch.
