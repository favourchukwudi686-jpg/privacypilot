# Evolve: Winning-Project Engineering Blueprint

This document translates lessons from verified Devpost hackathon winners into an implementation plan for Evolve, using the existing PrivacyPilot backend as its privacy and consent foundation. It is an engineering plan, not a claim that these capabilities are already implemented.

## Research inputs and transferable lessons

| Winning project | Verified achievement | Lesson adopted by Evolve |
|---|---|---|
| EcoLafaek | First place, AWS AI Agent Global Hackathon | Multimodal evidence intake, chained tools, semantic search, public impact dashboards, and a real civic use case. |
| SalesShortcut | Grand Prize, Google Cloud Agent Development Kit Hackathon | Specialist agents, manager/orchestrator, A2A communication, parallel fan-out/gather, iterative critique, and real integrations. |
| LORE | Grand Prize, GitLab AI Hackathon | Routed specialist agents, persistent organizational memory/knowledge graph, loop prevention, visual dashboard, and meaningful automated tests. |
| AegisAgent | Second place, AWS AI Agent Global Hackathon | Evidence curation, policy interpretation, compliance reasoning, explainable decisions, confidence calibration, and regression evaluation. |
| Province | Third place, AWS AI Agent Global Hackathon | Structured document extraction, verified knowledge sources, explicit field mapping, and auditable workflow automation. |
| Call Prep Agent | Grand Prize, Agentforce Virtual Hackathon | Context gathering from authorized sources and concise, useful briefings embedded in the user's workflow. |

## Product direction

Evolve is a privacy-first open agentic website: users give it an objective; an orchestrator forms a bounded plan; specialist agents discover and collaborate with other agents; a policy engine checks every data disclosure and consequential action; independent verifiers inspect outputs; and the user receives a result with evidence and an audit trail.

The differentiator is not the number of agents. It is interoperable agents whose identity, permissions, actions, and results can be inspected and verified.

## Capabilities to implement

### P0 — Open Agentic Web conformance
- Publish a publicly accessible, specification-conforming agent-network JSON manifest.
- Ship a browser-executable runtime file using standard web technologies.
- Provide a working browser UI for users and external agents.
- Support discovery and invocation by another agentic website, and document the protocol.
- Add automated conformance tests for manifest, runtime, discovery, invocation, and error cases.

Acceptance: a clean browser session can load the public site, fetch its manifest, run the browser runtime, invoke a declared capability, and receive a schema-valid response.

### P0 — Trust and privacy enforcement (existing foundation to harden)
- Preserve privacy passports, least-privilege field minimisation, scoped consent, revocation, and append-only audit events.
- Bind every approval to the exact agent identity, purpose, destination, fields, expiry, and action.
- Reject stale, replayed, over-broad, revoked, or mismatched approvals.
- Add signed agent identity/manifest verification and explicit trust status.
- Never transmit user data during inspection; require a separate authorized execution step.

Acceptance: automated tests prove unauthorized, expired, replayed, revoked, and over-scoped requests are denied; approved requests disclose only approved fields.

### P1 — Orchestrator and specialist agents (SalesShortcut + LORE)
- Build a supervisor/router that converts a user objective into a typed task plan.
- Start with a small set of roles: Research, Planner, Executor, Privacy/Policy, Verifier, and Reporter.
- Use parallel fan-out only for independent tasks; gather and reconcile outputs deterministically.
- Add critique/refinement with bounded retries, budgets, deadlines, and loop detection.
- Use a documented agent-to-agent protocol and typed request/response contracts.
- Keep each agent independently addressable through its manifest.

Acceptance: a multi-step task can be delegated, agents can exchange schema-valid messages, loops/timeouts are bounded, and the run produces a trace showing every step.

### P1 — Evidence and verification engine (AegisAgent + Province)
- Require structured claims with source references, timestamps, and provenance.
- Add a verifier that checks claims against evidence and marks unsupported or conflicting claims.
- Use confidence and uncertainty fields; do not present model confidence as factual certainty.
- Maintain a curated evaluation set and regression tests for critical workflows.
- Make outputs explainable: show which evidence and policy rules informed each decision.

Acceptance: unsupported claims are flagged, conflicting evidence is surfaced, and repeated test runs are scored against a fixed evaluation set.

### P1 — Persistent memory and knowledge graph (LORE)
- Store task history, agent capabilities, verified facts, provenance, and user-approved preferences separately.
- Track source, timestamp, confidence, and expiry for every stored fact.
- Prevent circular agent delegation and stale knowledge from being treated as current.
- Give users controls to inspect, correct, export, and delete their stored information.

Acceptance: memory can be queried across sessions with provenance; stale or deleted facts are not silently reused.

### P2 — Multimodal and impact workflows (EcoLafaek)
- Add optional image/document intake for user-selected tasks.
- Extract structured observations, then require evidence checks before creating actions.
- Add a public impact dashboard with real measured usage and outcome metrics, never fabricated counters.
- Start with a focused, measurable use case rather than a generic agent marketplace.

Acceptance: uploaded evidence is processed through a traceable pipeline, user approval gates external actions, and dashboard metrics are calculated from persisted events.

### P2 — Workflow-native briefings and integrations (Call Prep Agent)
- Generate concise briefings from sources the user explicitly connects or authorizes.
- Integrate external services only through scoped, revocable credentials.
- Keep approvals and result summaries in the workflow where the user initiated the task.

Acceptance: a briefing includes source links and a clear freshness timestamp; integrations cannot access unrelated data.

## Architecture boundaries

- Browser: public website, manifest loader, browser runtime, agent chat/task UI, consent prompts, trace viewer.
- API: agent registry/discovery, orchestration, policy/consent service, task execution, evidence verification, audit/history.
- Storage: relational records for identities, permissions, tasks, and audit events; optional vector/graph index for provenance-aware memory.
- Integrations: isolated adapters with least-privilege credentials, explicit user authorization, timeouts, and rate limits.
- Observability: correlated run IDs, per-agent traces, structured logs, latency/cost budgets, and redacted sensitive values.

## Security and reliability requirements

- No secrets in browser bundles, manifests, logs, or repository files.
- No external side effects during planning or inspection.
- Human approval for sensitive disclosures and consequential actions.
- Strict schemas and input validation at every agent boundary.
- Rate limiting, authentication, tenant/owner isolation, secret rotation, and database migrations before production.
- Fail closed when identity, consent, policy, or verification cannot be established.
- Tests cover authorization, replay, expiry, revocation, isolation, tool errors, timeouts, loops, and malformed agent responses.

## Delivery sequence

1. Inspect the current repository and challenge specification; preserve working PrivacyPilot APIs.
2. Implement and test Open Agentic Web manifest + browser runtime + user interface (mandatory submission gate).
3. Harden agent identity, scoped consent, revocation, and external invocation.
4. Implement the small orchestrator and A2A protocol with traceable task runs.
5. Add evidence verifier, provenance-aware memory, and evaluation suite.
6. Add one focused multimodal real-world workflow and measurable impact dashboard.
7. Deploy publicly, run conformance/security/regression checks, and prepare a truthful browser demo.

## Non-goals

- Do not copy winners' products, branding, code, or proprietary assets.
- Do not inflate the agent count merely for marketing.
- Do not claim integrations, autonomy, security, test coverage, or deployment until implemented and verified.
- Do not sacrifice Open Agentic Web conformance for extra features.

## Source references

- Open Agentic Web Challenge requirements and judging: https://cognizant-agenticweb.devpost.com/
- Official challenge rules and submission requirements: https://cognizant-agenticweb.devpost.com/rules
- EcoLafaek winner profile: https://devpost.com/software/ecolafaek
- SalesShortcut winner profile: https://devpost.com/software/salesshortcut
- Devpost story on SalesShortcut's evolution into a business: https://info.devpost.com/blog/hackathon-winning-project-salesshortcut
- LORE / GitLab AI Hackathon winners: https://about.gitlab.com/blog/gitlab-ai-hackathon-2026-meet-the-winners/
- AWS AI Agent Global Hackathon winners: https://aws-agent-hackathon.devpost.com/updates/38140-congratulations-to-the-winners-of-the-aws-ai-agent-global-hackathon
- Province winner profile: https://devpost.com/software/province
- AegisAgent winner profile: https://devpost.com/software/aegisagent-an-insurance-claim-app-fully-developed-by-kiro
- Call Prep Agent winner story: https://info.devpost.com/customer-stories/salesforce-hackathons-on-devpost
