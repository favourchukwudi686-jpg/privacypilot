# PrivacyPilot — Open Agentic Web implementation plan

Status: scope approved; implementation not yet complete.
Target: Open Agentic Web MVP Profile 0.3 (Devpost accepts 0.2 or 0.3).
Working branch: feature/open-agentic-web

## Product outcome

A public, browser-executable PrivacyPilot agentic website. Visitors can manage a privacy passport, inspect a real data request, approve only a minimal set of fields for a named destination and purpose, revoke consent, and inspect an audit trail. A second independently hosted agent network can be loaded only after the visitor approves the peer origin and intended request. The peer graph executes in the caller's browser; the peer never receives the caller's model credential or private context unless explicitly permitted.

## Existing foundation to preserve

The FastAPI service already provides SQLite-backed passports, field minimisation, inspection, scoped consent decisions, revocation, and audit history. Keep these APIs as the protected service layer and extend them with ownership isolation, expiry-aware consent verification, CORS/public artifact handling, and tests. Do not represent peer transport as implemented: the current README explicitly says it is not yet implemented.

## Architecture

- **Web client:** Vite + TypeScript/JavaScript, semantic HTML/CSS, responsive accessible UI. No static mock screens: every primary action calls the actual API or browser runtime.
- **Browser agent runtime:** JavaScript orchestration in the browser, based on the official Open Agentic Web reference runtime and published runtime contract. Validate the network before any model call; enforce finite depth, invocation, remote-call, concurrency and time budgets.
- **Portable network:** resolved data-only JSON network definition with a small, grounded multi-agent graph: Discovery, Risk Analyst, Consent, Protection and Audit roles. Use the Neuro SAN-compatible model and exact manifest fields expected by the MVP.
- **Public interoperability bundle:** root `agent-manifest.json`, resolved `.network.json`, and `links.json`; serve public artifacts with CORS. Keep existing `/.well-known/agent.json` endpoints only as optional discovery metadata, not as a substitute for the required manifest.
- **Peer collaboration:** explicit approval before any third-party manifest fetch or MCP discovery/call. Resolve an exact named network from the peer manifest, validate it, then execute it locally in the caller browser. Enforce origin policy, redirect re-consent, field allow-lists and deny-by-default private-context forwarding.
- **Model configuration:** visitor-selected OpenAI-compatible router/model and BYOK in browser. Never put keys in URLs, manifests, prompts, logs, traces, peer requests or API payloads. Prefer a limited-scope key.
- **Backend:** retain FastAPI + SQLite for initial deployment; add strict passport ownership/authentication, consent verification and safe site actions. Never expose server secrets to the browser. Evaluate managed production persistence before public launch.
- **Hosting:** Railway HTTPS deployment, environment-based secrets, health check, and public artifact CORS.

## User-visible core journey

1. Visitor creates or opens a privacy passport and sets allowed/denied data fields.
2. Discovery agent identifies a request's destination, purpose and requested fields.
3. Risk Analyst explains the risk and recommends the minimum fields.
4. Consent agent presents the exact destination, purpose, fields and expiry. No transfer occurs before approval.
5. Protection action checks current, unexpired, non-revoked consent before any permitted transfer.
6. Audit agent displays immutable event history for inspection, approval, rejection and revocation.
7. Visitor explicitly approves a second site's origin and network. PrivacyPilot fetches the peer's public manifest/network, validates it, and runs the peer graph in the visitor's browser with only explicitly allowed context.

## Non-negotiable safety rules

- No automatic data transfer from inspection or model output.
- Consent binds to exact destination, purpose, field set and expiry; revocation/expiry blocks subsequent access.
- Validate every action argument against a schema; show destination and arguments before writes or irreversible actions.
- Treat write timeout/disconnect as unknown outcome; never auto-repeat an uncertain write.
- Do not send API keys or passport tokens to peer origins.
- Deny private-context forwarding by default; allow only named fields after user approval.
- Reject malformed networks, invalid front agents, missing references, unsupported executable definitions, disallowed origins, cycles/over-budget execution.
- Never claim an external operation succeeded without a verified service result.

## Implementation sequence and checkpoints

1. **Conformance baseline:** inspect current tests and official profile; add Node toolchain and test harness. Checkpoint: baseline API tests pass.
2. **Portable artifacts:** build Neuro SAN-compatible network JSON, root manifest, links and peer policy. Checkpoint: public files parse and validate against the official schema/tooling.
3. **Browser runtime:** integrate the reference runtime and validation/budget controls. Checkpoint: internal multi-agent handoff works in a real browser.
4. **Real interface:** implement passport, request inspection, consent, revocation, audit, model settings and chat/runtime controls. Checkpoint: every primary UI action reaches a real API/runtime result.
5. **Consent enforcement:** harden ownership, expiry, revocation and exact scope checks; test negative cases. Checkpoint: denied, expired, revoked and over-broad approvals fail closed.
6. **Peer interoperability:** create a separately served peer fixture/site, require consent before fetch, execute its named graph locally, filter context and isolate credentials. Checkpoint: two origins collaborate; peer receives no caller key or private fields.
7. **Conformance and security:** run API tests, browser tests and official `conformance/check_site.mjs`; fix all failures. Checkpoint: documented report, not an assumed pass.
8. **Deployment:** configure Railway HTTPS, CORS, secrets and persistence; verify health and public manifest/network URLs. Checkpoint: public site works from a clean browser.
9. **Demo and submission:** record a browser demo under two minutes, capture screenshots, document significant post-submission-period changes and complete Devpost fields. Checkpoint: user reviews final evidence before submission.

## Acceptance gates

- The browser, not the backend, executes the portable agent graph.
- Required public artifacts and the site page pass the official checker.
- The app demonstrates an actual, consent-gated cross-origin network load and local peer execution.
- A browser test proves the peer receives neither the visitor's model key nor unapproved private context.
- Consent, expiry, revocation, denied origin, invalid network and execution-budget tests pass.
- A clean visitor can use the deployed site and reproduce the demo.
