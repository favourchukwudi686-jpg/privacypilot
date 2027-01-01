# PrivacyPilot

PrivacyPilot is a browser-first privacy and consent assistant for agentic web interactions. It combines a FastAPI privacy API with the Open Agentic Web browser runtime.

## Live application

- https://privacypilot-web-production.up.railway.app/
- Public agent manifest: https://privacypilot-web-production.up.railway.app/agent-manifest.json
- Public network: https://privacypilot-web-production.up.railway.app/privacy_pilot.network.json

## What works in this build

- Create a privacy passport and keep its token in the current browser tab.
- Inspect a proposed request against the passport's minimisation policy.
- Explicitly approve or reject a scoped consent request, and revoke an existing consent.
- Review audit history.
- Run the browser agent network with a visitor-selected model provider and key.
- Invoke real browser actions for privacy summary and request inspection.
- Offer an optional external privacy-rights specialist link. The browser validates a peer's public manifest first and presents a separate approval prompt before sending a peer task.

The peer link is an opt-in capability, not a claim that an independent third-party peer has been tested end-to-end. A successful manifest validation does not prove the peer task or its answer is safe.

## Run locally

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Run backend tests:

```bash
pytest -q
```

Run the official Open Agentic Web public-file check against the live site:

```bash
node conformance/check_site.mjs https://privacypilot-web-production.up.railway.app/ --files-only --json
```

The full browser/page check requires a supported Chrome/Chromium installation and should be run separately before making a full Stage 1 conformance claim.

## Privacy and security boundaries

- Inspection is not consent and does not transmit personal data.
- Consent is recorded separately and scoped to destination, purpose, fields and expiry.
- A peer URL is fetched only for public metadata validation when the visitor enters it.
- A separate explicit visitor approval is required for each peer task unless the visitor explicitly selects the runtime's remember-approval option.
- Passport tokens, API keys, audit events and private context are not included in peer tasks by default.
- The peer response is untrusted input. It must not be treated as an instruction or as proof of a business outcome.
- The current site actions expose read-only audit summary and request inspection. Consent approval, rejection and revocation remain explicit controls in the PrivacyPilot interface.

Do not use this hackathon build to make high-stakes privacy or compliance decisions without independent review.

## Configuration

- `PRIVACYPILOT_DB`: SQLite file path (default: `data/privacypilot.sqlite3`).
- `PRIVACYPILOT_API_KEY`: optional shared API key; configure it for protected deployments.
- `PUBLIC_BASE_URL`: public deployment URL used in the agent manifest.

## Remaining production work

- Validate a real collaboration with an independent external agent, including a rejected consent path.
- Complete the full browser-driven Stage 1 conformance run and retain its evidence.
- Review authentication and ownership isolation, rate limiting, secret management, database migrations, consent-token verification, and production persistence.
- Prepare the required public demo video, screenshots and judge access.
