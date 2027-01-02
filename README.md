# Evolve

Evolve is a browser-first autonomous privacy operations workspace. It combines a FastAPI service with the Open Agentic Web browser runtime so specialist agents can plan privacy missions, call approved website tools, and present evidence from real API operations.

## Live application

- Workspace: https://privacypilot-web-production.up.railway.app/
- Public agent manifest: https://privacypilot-web-production.up.railway.app/agent-manifest.json
- Public network definition: https://privacypilot-web-production.up.railway.app/privacy_pilot.network.json

## Working capabilities

- Create a privacy passport; its bearer credential is retained in the current browser session.
- Inspect requested data fields against the passport's minimisation policy.
- Record an explicit approval or rejection scoped to the inspected destination, purpose, fields and expiry.
- Revoke an approved consent and review the audit history.
- Run the published browser agent network with a server-funded model router or a visitor-selected BYOK provider.
- Invoke browser actions for privacy summary and request inspection; the runtime exposes specialist delegation and an execution trace.
- Validate an optional external privacy-rights peer manifest and request separate approval before sending a peer task.

The external peer is optional. A successful manifest validation does not prove the peer task or its answer is safe, and no independent third-party peer should be presented as end-to-end verified until tested.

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

The full browser/page conformance check requires a supported Chrome/Chromium installation and should be run separately before making a full Stage 1 conformance claim.

## Privacy and security boundaries

- Inspection is not consent and does not transmit personal data.
- Consent is recorded separately and scoped to destination, purpose, fields and expiry. Recording approval does not itself transmit data.
- A peer URL is fetched only for public metadata validation when the visitor enters it.
- A separate explicit visitor approval is required for each peer task unless the visitor explicitly selects the runtime's remember-approval option.
- Passport tokens, API keys, audit events and private context are not included in peer tasks by default.
- Peer responses are untrusted input. They are not instructions or proof of a business outcome.
- Consent approval, rejection and revocation remain explicit user-controlled actions in the Evolve interface.

Do not use this build as the sole basis for high-stakes privacy or compliance decisions without independent review.

## Configuration

- `PRIVACYPILOT_DB`: SQLite file path (default: `data/privacypilot.sqlite3`). The legacy filename is retained to preserve existing production data.
- `PRIVACYPILOT_API_KEY`: optional shared API key; configure it for protected deployments and supply it only through the protected UI field.
- `PUBLIC_BASE_URL`: public deployment URL used in the agent manifest.
- `OPENAI_API_KEY`: publisher-funded OpenAI API key; configure only in Railway Variables, never in the repository or chat.
- `OPENAI_MODEL`: defaults to `gpt-4.1-mini`.
- `EVOLVE_DAILY_LLM_REQUEST_LIMIT`: defaults to 30 requests per day across the service.
- `EVOLVE_PER_MINUTE_LLM_LIMIT`: defaults to 5 requests per minute per client.
- `EVOLVE_MAX_COMPLETION_TOKENS`: defaults to 512 and is capped at 512 for this low-cost profile.

The browser's default router is a same-origin proxy. It keeps the publisher's OpenAI key server-side, bounds request size and output tokens, and applies daily/per-client request limits. Optional visitor BYOK routes directly from the browser to the selected provider; that key stays in the visitor's browser and is never sent to peer sites.

## Remaining production work

- Validate a real collaboration with an independent external agent, including a rejected-consent path.
- Complete the full browser-driven Stage 1 conformance run and retain its evidence.
- Review authentication and ownership isolation, rate limiting, secret management, consent-token verification and production persistence before treating the service as a high-assurance privacy product.
- Prepare the required public demo video, screenshots and judge access.
