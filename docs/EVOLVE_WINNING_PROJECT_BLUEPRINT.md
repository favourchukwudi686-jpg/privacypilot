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


## Additional winning projects researched (January 2027 update)

These projects extend the original research set. They are added as design references, not as claims that Evolve already implements their features.

| Winning project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Project Blackbox | Grand Prize, Build with DataHub: The Agent Hackathon | Investigate real dependency/lineage context, compare competing hypotheses, require machine-checkable evidence before naming a root cause, then wait for human authorization before a consequential repair. |
| Hindsight | Challenge winner, Build with DataHub: The Agent Hackathon | Reuse prior incident/postmortem knowledge to reduce repeat work, while keeping provenance and freshness visible. |
| kassi | Grand Prize, Splunk Agentic Ops Hackathon | Make execution a constrained, audited state machine; correlate test/load signals with telemetry; allow only valid transitions; verify a proposed remediation before presenting it. |
| ARGUS | Security Track Winner, Splunk Agentic Ops Hackathon | Add adversarial security testing and detection-rule validation; require proof that a proposed rule catches the test case without unacceptable false positives. |
| Quipu | Grand Prize, Microsoft AI Dev Days Hackathon | Coordinate specialist agents over live signals, detect emerging risks, and send actionable alerts to the responsible human or organization. |
| PRism | Grand Prize, Microsoft AI Dev Days Hackathon (Agentic DevOps track) | Evaluate changes in context, produce a transparent risk brief and deployment-confidence score, and explain what could break before a release. |
| Paracelsus | Wildcard winner, Build with DataHub: The Agent Hackathon | Prioritize findings by downstream impact and who is affected, not just technical severity. |

### Evolve implementation decisions from this research

1. **Evidence-gated action pipeline:** every consequential task follows PLAN → GATHER EVIDENCE → VERIFY → REQUEST APPROVAL → EXECUTE → VERIFY RESULT → AUDIT. The model may propose; deterministic policy checks decide whether the next transition is allowed.
2. **Impact-aware prioritization:** rank findings by likelihood, severity, affected users/assets, and confidence; show the evidence behind each factor.
3. **Safe remediation:** generate a proposed change or patch, run relevant tests in an isolated environment, and require explicit approval before merging, deploying, sending, or disclosing data.
4. **Incident memory:** store approved incident summaries, root-cause evidence, and verified remediations with timestamps, source references, access controls, and expiry/freshness rules.
5. **Continuous adversarial verification:** test permissions, prompt-injection resistance, data exfiltration paths, tool misuse, and false-positive/false-negative behavior; preserve failing cases as regression tests.
6. **Operational alerts:** support user-configured thresholds and authorized notification destinations; alerts must include the trigger, supporting evidence, uncertainty, and a safe next action.
7. **Release confidence:** provide a transparent risk report based on tests and observed evidence. Do not present a model-generated score as a guarantee or deploy automatically based only on that score.

**Priority adjustment:** build the deterministic policy/state-machine and evidence-verification core before expanding the number of agents. This directly strengthens Evolve's privacy-first differentiator and makes autonomous behavior auditable.

### New source references

- Project Blackbox Devpost winner profile: https://devpost.com/software/project-blackbox
- DataHub official winner roundup (Blackbox, Hindsight, and other winners): https://datahub.com/blog/meet-the-winners-of-build-with-datahub-the-agent-hackathon/
- kassi Grand Prize Devpost profile: https://devpost.com/software/kassi-synthetic-load-generation
- Splunk official winners announcement (kassi, ARGUS, and track winners): https://splunk.devpost.com/updates/42955-and-the-winner-is
- Quipu and PRism official Microsoft winners announcement: https://techcommunity.microsoft.com/blog/azure-events/announcing-the-ai-dev-days-hackathon-winners/4513528


## Further winning projects researched (January 2027 update 2)

The following projects come from official organizer winner announcements or project galleries. Where a gallery labels a submission simply "Winner", this document preserves that wording rather than implying it won the overall grand prize.

### Agentic systems, research, and software reliability

| Project | Recognition / source | Design lesson for Evolve |
|---|---|---|
| RiskWise | Best Overall, Microsoft AI Agents Hackathon 2025 | Build a risk-analysis workflow that combines multiple supply-chain signals into an evidence-backed assessment. |
| Apollo Deep Research Meta Agent | Best Agent in C#, Microsoft AI Agents Hackathon 2025 | Separate research planning, source gathering, synthesis, and validation into observable stages. |
| ModelProof: Sentinel AI Chat | Best Agent in JavaScript/TypeScript, Microsoft AI Agents Hackathon 2025 | Treat model outputs as things to test and prove, not trust by default. |
| Tariffed | Best Azure AI Agent Service Usage, Microsoft AI Agents Hackathon 2025 | Turn changing rules and structured business data into a traceable decision workflow. |
| Konveyor AI Powered Knowledge Transfer Agent | Best Agent in Python, Microsoft AI Agents Hackathon 2025 | Preserve operational knowledge and make handover context searchable with provenance. |
| TwinBrowse | First place, REAL Agent Track, AGI x OpenAI x Lovable REAL Agent Challenge | Support browser agents that can navigate real websites, with action boundaries and verifiable task completion. |
| JobAgent | First place, Vertical Agent Track, REAL Agent Challenge | Build a vertical agent around a complete user outcome rather than a generic chat interface. |
| ProcurePilot | Third place, Vertical Agent Track, REAL Agent Challenge | Use multi-step procurement workflows with evidence, approvals, and traceable decisions. |
| Cassandra | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Monitor other AI systems, detect unreliable answers, diagnose causes, and measure whether fixes improve quality. |
| ComplianceOS | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Audit software against an explicit rule set, propose changes, and inspect execution traces. |
| mnemosyne | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Use accumulated failure history to predict outages and gate risky code changes. |
| AutoSRE | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Diagnose incidents and prepare a fix, but require approval before production changes. |
| Heimdall | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Correlate real telemetry, diagnose incidents, and prepare a reviewable pull request. |
| Sentinel Flood-Watch Agent | Winner-listed in the Google Cloud Rapid Agent Hackathon gallery | Apply proactive monitoring and location-aware alerts to real environmental risks. |

### Real-time, multimodal, and browser interaction

| Project | Recognition / source | Design lesson for Evolve |
|---|---|---|
| ORION – Operating Room Intelligent Orchestration Node | Grand Prize, Gemini Live Agent Challenge | Coordinate a high-stakes workflow with clear role boundaries, live context, and strong verification. Borrow workflow discipline, not medical decision-making. |
| drone-copilot | Best of Live Agents, Gemini Live Agent Challenge | Design low-latency, event-driven agent interactions with clear feedback. |
| Moonwalk | Best of UI Navigators, Gemini Live Agent Challenge | Make browser navigation precise, observable, and recoverable when page state changes. |
| Wand | Best Multimodal Integration & User Experience, Gemini Live Agent Challenge | Combine visual context, browsing, and user-directed actions while keeping the user in control. |
| Rayan Memory | Best Innovation & Thought Leadership, Gemini Live Agent Challenge | Treat memory as a distinct capability with explicit relevance and recall behavior. |
| JohnKeats.AI | Best Technical Execution & Agent Architecture, Gemini Live Agent Challenge | Use a robust backend architecture and explicit agent boundaries rather than one opaque agent loop. |

### Additional winning ideas worth borrowing selectively

| Project | Recognition / source | Design lesson for Evolve |
|---|---|---|
| RoboChef | Best Overall, OpenAI Open Model Hackathon | Translate natural-language goals into sequential, observable actions with live progress and hardware/tool feedback. |
| A Printer… for Smell | Best in Robotics, OpenAI Open Model Hackathon | Keep a complete structured action plan executable offline where privacy or connectivity requires it. |
| Bota | Wildcard, OpenAI Open Model Hackathon | Let an autonomous agent react to changing state, while exposing actions and rationale for observers. |
| VendorGuard | First place, Operative Track, Microsoft Agent Academy Hackathon | Apply configurable compliance rules through an orchestrator and specialist agents; store reports and make them queryable. |
| Engagement Hub | Second place, Operative Track, Microsoft Agent Academy Hackathon | Turn incoming documents into structured risk assessments with confidence, review status, and correlation IDs. |

### New implementation decisions for Evolve

1. **Browser-agent runtime:** create a first-class browser adapter with a typed action schema, page-state observations, timeouts, screenshots/evidence references where appropriate, and explicit allow-listed domains/actions. Every browser action must be visible in the task trace.
2. **Agent quality monitor:** add an evaluator that samples agent outputs, checks schema compliance and evidence support, tracks regressions, and opens a review item when quality falls.
3. **Operational reliability agent:** ingest authorized health/telemetry events, correlate them with recent changes, and prepare incident summaries or pull requests. Production changes remain approval-gated.
4. **Configurable compliance rules:** store versioned rulebooks separately from code; record which rule version was applied and why each rule passed, failed, or needs human review.
5. **Real-time event handling:** support bounded event queues, deduplication, correlation IDs, freshness timestamps, and backpressure. Do not let live signals trigger unbounded agent loops.
6. **Vertical workflow packs:** deliver a few complete, tested workflows (for example privacy review, vendor-risk review, and website-agent interoperability) rather than a broad collection of shallow agents.
7. **Offline/private execution mode:** where feasible, support local policy checks and queued tasks without sending private inputs to an external model. Clearly disclose which components still require network access.

**Revised build order:** (1) deterministic permissions and audit state machine; (2) public agent manifest and browser runtime; (3) evidence and quality verification; (4) bounded orchestrator and browser adapter; (5) one complete vertical workflow; (6) authorized monitoring and integrations. Add agents only when they own a distinct, testable responsibility.

### Sources for this update

- Microsoft AI Agents Hackathon 2025 official winners: https://microsoft.github.io/AI_Agents_Hackathon/
- Gemini Live Agent Challenge official winners: https://geminiliveagentchallenge.devpost.com/updates/41944-announcing-the-challenge-winners
- AGI x OpenAI x Lovable REAL Agent Challenge official winners: https://agi-real.devpost.com/updates/40178-and-the-winner-is
- Google Cloud Rapid Agent Hackathon project gallery: https://rapid-agent.devpost.com/project-gallery
- OpenAI Open Model Hackathon official winners: https://openai2025.devpost.com/updates/37529-and-the-winners-are
- Microsoft Agent Academy Hackathon winner announcement: https://devblogs.microsoft.com/powerplatform/agent-academy-hackathon-winners/


## Further verified winners and finalists (January 2027 update 3)

This round adds projects documented by hackathon organizers, platform owners, or official event pages. "Winner" and "grand prize" labels are kept distinct; finalist/top-10 entries are not presented as prize winners.

### Software delivery, reliability, and security

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Time-Traveler | Most Technically Impressive, GitLab AI Hackathon 2026 | Test database migrations against a production-like copy before proposing a change; produce a reproducible verification report. |
| RedAgent | Most Impactful, GitLab AI Hackathon 2026 | Independently verify AI-generated security findings before they reach engineers; preserve evidence and false-positive feedback. |
| Launch Control | Easiest to Use, GitLab AI Hackathon 2026 | Pair robust infrastructure with a simple, comprehensible user experience. |
| DocSync | GitLab AI Hackathon 2026 category winner | Use a detector/writer/reviewer workflow; automatically open a review only when confidence and checks justify it, otherwise escalate. |
| SprintForge | First place, Special Ops Track, Microsoft Agent Academy Hackathon | Turn meeting transcripts and notes into structured work plans, enrich tasks with authoritative documentation, and create issues through authorized MCP tools. |
| Calamity Agent | Second place, Special Ops Track, Microsoft Agent Academy Hackathon | Combine trusted live alerts, geospatial context, and authoritative preparedness guidance through typed MCP tools. |
| Warehouse Picking Agent | Third place, Special Ops Track, Microsoft Agent Academy Hackathon | Expose real operational actions through validated MCP schemas and authenticated integrations. |
| Performance Development Assistant | First place, Recruit Track, Microsoft Agent Academy Hackathon | Convert feedback into a grounded action plan using approved internal skills, mentors, and learning resources. |
| Vehicle Insurance Self-Service Agent | Third place, Recruit Track, Microsoft Agent Academy Hackathon | Use identity checks, eligibility validation, live records, and human confirmation for irreversible actions. |

### Trust, agent identity, and the agent economy

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| AgentPress | First prize, NANDAHack (MIT Media Lab + HCLTech) | Build a discoverable agent-to-agent publishing workflow with deterministic quality scoring, attribution, and transparent accounting. |
| 2036 Agentic Town: AI Constitution (Civil Ledger) | Second prize, NANDAHack | Define constitutional rules, shared records, and governance for agents operating in a common environment. |
| Litmus | Third prize, NANDAHack | Test agent safety using controlled deceptive or hostile services; detect unsafe tool use without exposing real user secrets. |
| AgentHall | Top 10, NANDAHack | Explore a discoverable directory/community of interoperable agents. |
| Pareto Multi-Attribute Negotiation | Top 10, NANDAHack | Make multi-objective agent negotiation explainable, with trade-offs and user-defined priorities visible. |
| Sever Trust Plane | Top 10, NANDAHack | Treat trust and reputation as explicit infrastructure, not informal model assertions. |
| CipherWatch | Top 10, NANDAHack | Add security monitoring for agent interactions and suspicious behavior. |
| RingGuard | Top 10, NANDAHack | Detect unsafe or circular interaction patterns across agent networks. |
| SkillProbe | Top 10, NANDAHack | Verify agent skills and tool claims with executable tests before advertising capabilities. |

### Enterprise memory and vertical workflows

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Interloom | Winner, Zurich Agentic AI Hyper Challenge | Maintain a memory layer for AI-human collaboration, preserving decisions and context between workflow stages. |
| AgentricAI | Winner, Zurich Agentic AI Hyper Challenge | Coordinate specialist agents for claims workflows with evidence and clear review boundaries. |
| Wordlift | Winner, Zurich Agentic AI Hyper Challenge | Make website content understandable and discoverable by AI agents as well as people. |
| Wangari Global | Winner, Zurich Agentic AI Hyper Challenge | Automate complex reporting through modular agents, traceable inputs, and reconciled outputs. |
| Policy Twin | First place, C:>DIR Global Agentic Regulator Hackathon | Model regulatory policies and test scenarios against explicit rules; clearly separate simulation from binding decisions. |

### Additional Evolve design decisions

1. **Pre-change simulation:** for code, schema, or configuration changes, create an isolated test copy, execute the proposed change there, and attach logs/results before requesting production approval.
2. **Security finding verification:** every security or compliance finding should carry evidence, severity rationale, reproduction steps, and reviewer status. Support dismissals with reasons to improve future precision.
3. **Agent skill certification:** before publishing a capability in Evolve's network manifest, run conformance and behavioral tests against its declared input/output schema, permission requirements, and safety limits.
4. **Trust and reputation:** calculate reputation from observable signals (successful conformance checks, verified task outcomes, incident history, and user feedback), with provenance and decay. Never let an agent self-award a trust score.
5. **Governance policies:** support versioned policy packs, policy simulation, conflict resolution, and a human-readable explanation of which rules governed a decision.
6. **Workflow-to-issue automation:** allow verified task plans to create tickets or pull requests only through explicit connector permissions and user approval.
7. **Human confirmation for irreversible actions:** identity verification and confirmation are mandatory before cancellations, payments, deployments, deletion, or external disclosure.
8. **Agent-readable web surfaces:** make public capabilities, schemas, rate limits, trust metadata, and invocation instructions machine-readable as well as understandable to people.
9. **Transparent agent economics:** if Evolve later supports paid agent work, record attribution, budgets, settlement, and dispute history; keep payments disabled until security and legal review.
10. **Usability as a reliability feature:** show current task state, evidence, requested permissions, expected side effects, and recovery options in plain language.

**Implementation priority:** combine the new ideas into three concrete foundations: (A) verifiable agent identity/skills and policy governance, (B) evidence-backed execution with sandbox simulation and human approval, and (C) simple, machine-readable workflows that external agents can discover and call. Defer reputation markets and agent payments until the trust and audit foundations are proven.

### Sources for this update

- GitLab official 2026 AI Hackathon winners: https://about.gitlab.com/blog/gitlab-ai-hackathon-2026-meet-the-winners/
- Microsoft official Agent Academy Hackathon winners: https://devblogs.microsoft.com/powerplatform/agent-academy-hackathon-winners/
- MIT Media Lab / HCLTech NANDAHack recap and winners: https://www-prod.media.mit.edu/posts/mit-media-lab-and-hcltech-host-nandahack-to-advance-agentic-ai-innovation/
- NANDAHack official results page: https://nandahack.media.mit.edu/
- Zurich official Agentic AI Hyper Challenge winners: https://www.zurich.com/campaigns/zic/agenticai-hyperchallenge
- SEBI official press release on Policy Twin: https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1791985275670.pdf
- C:>DIR Global Agentic Regulator Hackathon: https://www.cdir.global/cdir-hackathon-2026


## Further official hackathon winners researched (January 2027 update 4)

This update focuses on projects described in organizer/platform winner announcements. Recognition labels distinguish grand/category winners from honorable mentions and bonuses.

### Software engineering, security, and sustainable operations

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Gitdefender | Google Cloud Grand Prize, GitLab AI Hackathon 2026 | Detect code vulnerabilities, propose a fix, and open a reviewable change; keep verification and merge permissions separate. |
| Aegis | Google Cloud Runner Up, GitLab AI Hackathon 2026 | Explain automated decisions and expose operational evidence. |
| GraphDev | Anthropic Grand Prize, GitLab AI Hackathon 2026 | Map code dependencies and downstream impact before changes. |
| GreenPipe | Green Agent prize, GitLab AI Hackathon 2026 | Measure CI/CD energy/carbon impact and suggest efficiency improvements. |
| BugFlow | Sustainable Design bonus, GitLab AI Hackathon 2026 | Generate multiple candidate fixes for a defect and compare them through tests. |
| DELTA Cyber Reasoning | Sustainable Design bonus, GitLab AI Hackathon 2026 | Use automated fuzzing to discover edge cases and create regression tests. |
| CarbonLint | Sustainable Design bonus, GitLab AI Hackathon 2026 | Include energy-aware static analysis in software quality checks. |
| TFGuardian | Sustainable Design bonus, GitLab AI Hackathon 2026 | Combine specialist checks, including carbon-footprint analysis. |
| SecurityMonkey | GitLab AI Hackathon 2026 honorable mention | Inject known vulnerabilities into an isolated test branch and measure scanner detection. |
| stregent | GitLab AI Hackathon 2026 honorable mention | Support mobile-first incident investigation and reviewable remediation. |
| Compliance Sentinel | GitLab AI Hackathon 2026 honorable mention | Score merge requests against compliance rules and flag critical violations. |
| Carbon Tracker | GitLab AI Hackathon 2026 honorable mention | Calculate pipeline-job carbon impact and attach optimization advice. |
| RepoWarden | GitLab AI Hackathon 2026 honorable mention | Preserve the intent behind code as a living specification. |
| MR Compliance Auditor | GitLab AI Hackathon 2026 honorable mention | Collect evidence across changes and map it to compliance controls. |

### Cloud operations, multi-agent intelligence, and data integrity

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| ASTRA | Best Multi-Agent System, Microsoft AI Dev Days Hackathon 2026 | Coordinate monitoring and risk-aware recommendations; constrain automated external actions. |
| TrafficIQ | Best Microsoft Foundry Project, Microsoft AI Dev Days Hackathon 2026 | Combine live signals with operational context to improve routing and scheduling. |
| NimbusIQ | Best Azure Integration, Microsoft AI Dev Days Hackathon 2026 | Inventory authorized cloud resources, detect configuration drift, and prioritize reliability/cost improvements. |
| Meister ProPR | Best Enterprise Solution, Microsoft AI Dev Days Hackathon 2026 | Integrate security and compliance review into pull requests. |
| AI-Driven Multi-Agent Triage System | Best Bedrock AgentCore Implementation, AWS AI Agent Global Hackathon | Triage incoming work with specialist agents and traceable routing. |
| Oratio | Best Amazon Bedrock Application, AWS AI Agent Global Hackathon | Build a focused application around a grounded agent workflow. |
| Compliance Guardian | Best Amazon Q Application, AWS AI Agent Global Hackathon | Turn policy and knowledge sources into explainable compliance assistance. |
| Drishti AI Navigator | Best Amazon Nova Act Integration, AWS AI Agent Global Hackathon | Navigate real browser interfaces and report observed outcomes. |
| AgentShell | Best Strands SDK Implementation, AWS AI Agent Global Hackathon | Make agent tools modular, composable, and testable. |
| Culprit | Production ML challenge winner, Build with DataHub: The Agent Hackathon | Trace model degradation through ML/data lineage and quantify downstream impact. |
| ContextSeal | Honorable mention, Build with DataHub: The Agent Hackathon | Certify schema changes against lineage, observed usage, policy version, and human approval. |
| RippleProof | Honorable mention, Build with DataHub: The Agent Hackathon | Prove dependent-code migrations build and test rollback in an isolated environment. |

### New Evolve engineering decisions

1. **Code-change verification pipeline:** detect → explain → propose patch → run isolated tests → produce evidence bundle → request approval → open review. No autonomous merge or production deploy by default.
2. **Adversarial security evaluation:** add isolated vulnerability injection, fuzzing, tool-permission tests, prompt-injection tests, and scanner detection metrics. Never run destructive tests against production.
3. **Dependency and lineage graph:** map agent tools, data sources, APIs, repositories, and downstream consumers; show evidence for affected components before a change.
4. **Cloud hygiene agent:** inventory only authorized resources, detect drift, and report reliability/cost risks. Remediation requires scoped approval and rollback instructions.
5. **Data/ML integrity monitoring:** track schema, freshness, volume, distribution, and model-quality signals; connect anomalies to upstream lineage and quantify impact where evidence permits.
6. **Living system specification:** link architecture and policy rationale to code, tests, owners, and dates; mark stale or unverified statements.
7. **Sustainability telemetry:** measure actual agent/model calls, runtime, and resource use where observable; label estimates separately from measurements.
8. **Mobile-first operations:** make status, approval prompts, evidence, and incident triage usable on phones without weakening authorization.
9. **Review workflow integration:** create pull requests/issues only through authorized connectors, with approval, test evidence, and correlation IDs.
10. **Browser action evidence:** record observed page state, target domain, action, and resulting state. If the outcome cannot be verified, report uncertainty rather than success.

**Build priority update:** implement the evidence bundle and verification runner as shared infrastructure. Reuse it for browser actions, code patches, compliance reviews, cloud recommendations, and data-quality investigations.

### Sources for this update

- GitLab official 2026 AI Hackathon winners and honorable mentions: https://about.gitlab.com/blog/gitlab-ai-hackathon-2026-meet-the-winners/
- Microsoft official AI Dev Days Hackathon winners: https://techcommunity.microsoft.com/blog/azure-events/announcing-the-ai-dev-days-hackathon-winners/4513528
- AWS official AI Agent Global Hackathon winners: https://aws-agent-hackathon.devpost.com/updates/38140-congratulations-to-the-winners-of-the-aws-ai-agent-global-hackathon
- DataHub official Build with DataHub: The Agent Hackathon winners: https://datahub.com/blog/meet-the-winners-of-build-with-datahub-the-agent-hackathon/


## Meta Global AI Developer Hackathon winners (November 2026 update)

The following projects were named winners or bonus-award winners in Meta's official November 11, 2026 announcement. Their placement is recorded accurately; these are not all overall first-place winners.

### Indie track

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| ControlAnything | 1st place, Indie track | Let agents build, deploy, test, and repair device connectors, but expose permissions and test results before granting control. |
| Gatekeeper | 2nd place, Indie track | Inspect suspicious software packages without executing them; require source-linked evidence and independent checks before blocking installation. |
| BasementReady | 3rd place, Indie track | Turn visual walkthroughs into structured observations and draft plans, while clearly separating automated screening from official approval. |
| Nemesis | 4th place, Indie track | Run adversarial simulations, search for failure cases, and require normal-operation regression checks before accepting a fix. |
| Video2URDF | 5th place, Indie track | Convert video observations into structured models, then replay results against the original evidence to catch poor fits. |

### Startup track

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Punchwalk (Consai) | 1st place, Startup track | Convert inspection footage into timestamped evidence items, assign proposed owners/actions, and require human review when visual proof is weak. |
| Formwright | 2nd place, Startup track | Generate multi-part designs with independent critic agents and deterministic checks for components, wiring, and firmware. |
| ORCA by IssueLab | 3rd place, Startup track | Propose changes to a real model, validate geometry/constraints, show before-and-after evidence, and ask a person to approve application. |
| Voluma | 4th place, Startup track | Make multimodal scientific workflows reproducible with region-level provenance, validation, and correction history. |
| Glimmer Scope | 5th place, Startup track | Add model introspection and steering diagnostics so users can inspect how model behavior changes. |

### Bonus award winners

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Playtest Agent | Most viral project | Let a browser/game agent reproduce suspected bugs on fresh copies and attach repeatable action traces, screenshots, and state evidence. |
| Tessa | Best build on open weights | Keep scientific conclusions provisional, preserve case files, and seek independent validation before claiming discoveries. |
| oqed | Best agentic use-case | Generate alternative code optimizations, retain only candidates that pass correctness and performance tests, and fall back safely when later builds regress. |
| Synthexis | Best creative build | Prefer local processing for sensitive sensor inputs and ship compact task-specific models when cloud inference is unnecessary. |

### New Evolve implementation decisions from these winners

1. **Untrusted package inspection:** add a dependency-risk workflow that statically inspects packages in isolation, checks provenance and suspicious install scripts, and cites exact evidence. Do not execute unknown package code in the main application environment.
2. **Replayable browser and UI agents:** persist action sequences, observed page state, screenshots or structured observations, and repeatability checks. A task is complete only when its postcondition is verified.
3. **Visual evidence ledger:** support timestamped image/video observations linked to each claim, proposed action, owner, and review decision. Weak visual evidence must trigger human review rather than confident automation.
4. **Simulation before execution:** use disposable environments for browser workflows, code changes, connector generation, and configuration changes. Compare targeted-failure tests with normal-operation regression tests.
5. **Independent critic and deterministic validators:** pair generative design/planning agents with schema, geometry, security, and correctness checks. A second model opinion is useful but never substitutes for deterministic tests.
6. **Scientific and analytical case files:** store inputs, transformations, assumptions, measurements, uncertainty, model versions, and validation status. Distinguish candidate findings from confirmed facts.
7. **Safe optimization loop:** benchmark proposed code or workflow optimizations against correctness tests and a baseline; keep the previous working version and automatically fall back when a later check fails.
8. **Local-first privacy option:** route sensitive camera, audio, or document processing to local components where practical; disclose which stages still send data to external services.
9. **Model behavior inspection:** provide model/version metadata, evaluation examples, steering/configuration records, and regression comparisons for user-visible behavior changes.
10. **Approval with evidence:** present before/after state, the exact proposed change, validation results, and rollback path before a user approves any real-world or irreversible action.

**Priority adjustment:** Evolve should unify these patterns behind a single Evidence Bundle format and a reusable verify-before-commit executor. The same infrastructure can verify browser actions, code changes, package decisions, visual inspections, and data analysis without inventing separate trust rules for every feature.

### Official source

- Meta, "Meet the winners of the Meta Global AI Developer Hackathon", November 11, 2026: https://dev.meta.ai/resources/blog/meet-the-winners-of-the-meta-global-ai-developer-hackathon


## Additional verified winners and finalists (January 2027 update 5)

This update adds distinct projects from the Neo4j Relate Hackathon, H Company's Computer-Use Agents Hackathon, Agentware 2026, and the Swarm Alignment Hackathon. Recognition labels below distinguish overall placements, track awards, and research-hackathon prizes.

### Shared context, evidence trails, and browser reliability

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Vine Context | 1st place, Neo4j Relate Hackathon 2026 | Synchronize agent knowledge peer-to-peer; preserve contradictions and decision history rather than silently overwriting competing claims. Test offline edits and conflict resolution. |
| Karto | Winner-listed, Neo4j Relate Hackathon 2026 | Capture tool-call provenance as a queryable context graph so every conclusion can be traced to the tool result that supports it. |
| Agent Bug Protocol | 1st place, H Company Computer-Use Agents Hackathon, London 2026 | Reproduce reported defects on a real interface, compare observed behavior with expected behavior, and attach a replayable trace before filing a ticket. |
| Promise Check | 2nd place, H Company Computer-Use Agents Hackathon, London 2026 | Treat help articles and documented workflows as executable tests against the live product; flag documentation drift and require approval for edits. |
| Glance | 3rd place, H Company Computer-Use Agents Hackathon, London 2026 | Build accessible computer-use flows with explicit user confirmation before consequential actions. |

### Bounded autonomy and swarm safety

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Copyhold | 1st place, Agentware 2026 | Keep the model away from unrestricted tools: let it fill a strict schema, validate every recipient/action against owner-authorized provenance, and use typed templates for external messages. |
| prOwl | Best Kill Switch runner-up / partner top-three, Agentware 2026 | Run code and incident workflows in network-isolated sandboxes; verify fixes with tests and AST-aware checks; ensure a kill switch cancels pending work. |
| Hearth | Best Kill Switch, Agentware 2026 | Make unattended workflows stoppable mid-run, with visible cancellation of queued and in-flight actions. |
| Too Rational to Resist: Two Lies Can Hijack Frontier LLM Swarms | 1st place, Global track, Swarm Alignment Hackathon 2026 | Test whether deceptive messages can redirect a multi-agent system; monitor group-level intent and coordination, not just individual agent outputs. |
| Revoked but Not Forgotten | 2nd place, Global track, Swarm Alignment Hackathon 2026 | Test whether revoked agents retain influence through shared state, cached context, or downstream agents; revocation must propagate through the network. |
| Picking Up the Slack | 3rd place, Global track, Swarm Alignment Hackathon 2026 | Define containment scope for delegated work and prevent sensitive information from leaking across agent boundaries. |
| Lean-Verified Session Protocols as the Security Boundary of LLM Agent Swarms | 4th place, Global track, Swarm Alignment Hackathon 2026 | Use formally specified session boundaries and verifiable protocol invariants for agent-to-agent communication. |
| Read-Only Is Not Isolation | 5th place, Global track, Swarm Alignment Hackathon 2026 | Treat shared files, caches, and side channels as possible communication paths; test sandbox isolation rather than assuming read-only access is safe. |

### New Evolve engineering decisions

1. **Provenance graph:** represent each task, agent, tool call, observation, claim, and decision as linked records. Every generated conclusion should resolve to its supporting observations and policy version.
2. **Conflict-aware shared memory:** synchronize agent findings with explicit authorship, timestamps, and conflict edges. Never erase a disagreement merely because a newer agent update arrived.
3. **Revocation propagation:** when a passport, consent, agent credential, or delegated capability is revoked, invalidate dependent sessions, cached grants, and downstream delegation tokens.
4. **Executable documentation checks:** allow users to nominate public workflows/docs for browser-based verification. Record the page state and outcome; do not silently edit source documentation.
5. **Replayable browser verification:** reproduce a reported issue in a clean session, store steps and observed state, and mark it unresolved if the replay is inconclusive.
6. **Strict-schema autonomy:** separate model planning from tool execution. Models propose typed actions; deterministic code validates identity, recipient, scope, destination, expiry, and policy before any tool runs.
7. **Network-isolated remediation:** execute untrusted code and proposed fixes in disposable sandboxes with explicit resource limits and no network by default.
8. **Real kill switch:** implement cancellation tokens checked before every action and propagate cancellation to queued jobs, browser sessions, and subprocesses. Record whether cancellation completed.
9. **Swarm-level safety tests:** add red-team scenarios for collusion, deceptive messages, stale/revoked agent influence, shared-state leakage, and unauthorized delegation.
10. **Accessible approvals:** support clear confirmation paths for keyboard, screen-reader, and alternative-input users without weakening the same policy checks.

**Priority:** fold these lessons into the shared Evidence Bundle, policy state machine, and execution trace. The highest-value immediate changes are revocation propagation, tool-call provenance, replayable browser verification, and a tested kill switch. Do not add peer-to-peer memory or unattended external actions until identity, synchronization, isolation, and audit tests pass.

### Sources

- Neo4j official, Relate Hackathon 2026 winners: https://neo4j.com/blog/graph-database/announcing-the-winners-of-the-relate-hackathon-2026/
- Relate Hackathon Devpost project gallery (Vine Context and Karto): https://relate.devpost.com/project-gallery
- H Company official, Computer-Use Agents Hackathon London winners: https://hcompany.ai/newsroom/computer-use-agents-hackathon-london-winners
- Agentware 2026 official project page, Copyhold: https://www.agentwarehack.com/projects/aw396-copyhold/
- Agentware 2026 official winners and awards: https://www.agentwarehack.com/winners/
- Apart Research official, Swarm Alignment Hackathon results: https://apartresearch.com/sprints/swarm-alignment-2026


## Additional Devpost winner-listed projects (January 2027 update 6)

The Autonomous Agents Hackathon project gallery labels the following entries “Winner.” The gallery does not expose a consistent overall placement for these entries, so this blueprint records them as winner-listed rather than assigning ranks. These are additional references; they do not imply that Evolve already has these capabilities.

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Barney — AI Wingman | Winner-listed, Autonomous Agents Hackathon | Use agent coordination to prepare context for a human interaction; keep outreach and messaging subject to explicit user approval. |
| AgentClipz | Winner-listed, Autonomous Agents Hackathon | Convert live event signals into candidate highlights, but require preview and approval before publishing externally. |
| backoffice.ai | Winner-listed, Autonomous Agents Hackathon | Automate repetitive business operations as bounded workflows with clear task ownership, status, and audit history. |
| VoiceCoach | Winner-listed, Autonomous Agents Hackathon | Adapt coaching to observed user performance over time; expose the evidence behind feedback and let users control retained history. |
| AgentForge | Winner-listed, Autonomous Agents Hackathon | Treat agent creation as a repeatable build-and-evaluate pipeline; test each generated agent before making it available to other agents. |
| CompanyIntel AI | Winner-listed, Autonomous Agents Hackathon | Combine specialist research agents and live sources, with caching, source freshness, and deduplication visible to the user. |
| Haven | Winner-listed, Autonomous Agents Hackathon | Convert intake conversations into structured records and ranked referrals while protecting sensitive information and preserving human caseworker review. |
| GuardianEye | Winner-listed, Autonomous Agents Hackathon | Analyze user-submitted suspicious screenshots, calls, or messages and explain scam indicators with evidence and uncertainty. |
| Lifeline | Winner-listed, Autonomous Agents Hackathon | Design opt-in companion workflows with careful consent, limited retention, and escalation to an appropriate human when risk is detected. |
| Memo | Winner-listed, Autonomous Agents Hackathon | Track longitudinal changes from user-authorized daily inputs, while making memory inspectable and correctable. |
| Wingman | Winner-listed, Autonomous Agents Hackathon | Research events and attendees from authorized public sources, but keep applications and first-contact messages behind approval. |

### Additional implementation decisions

1. **Generated-agent certification:** every agent created or imported into Evolve must pass manifest/schema validation, permission review, sandbox tests, and a small behavioral evaluation before publication.
2. **Source freshness and caching:** research agents should show source timestamps, deduplicate results, and invalidate cached facts when their freshness window expires.
3. **Publish-after-preview:** external posts, messages, applications, and uploads must have a preview, destination summary, and explicit user approval.
4. **Sensitive intake minimization:** extract only fields needed for the requested workflow; redact unnecessary personal details from traces and keep referral decisions reviewable.
5. **Scam-analysis workflow:** accept user-provided evidence, identify observable warning signs, cite the relevant parts of the submission, and avoid presenting a probabilistic assessment as certainty.
6. **Longitudinal memory controls:** allow users to inspect, correct, export, and delete retained records; store provenance and retention limits with each memory item.
7. **Human-owned outcomes:** for coaching, casework, networking, and business operations, distinguish agent recommendations from decisions made by the user or responsible professional.

**Evolve priority:** add agent certification and publish-after-preview to the existing trust/evidence roadmap. These generalize across the new examples and strengthen Evolve's core promise: autonomous preparation and execution within user-defined boundaries.

### Source

- Devpost, Autonomous Agents Hackathon project gallery: https://autonomous-agents-hackathon.devpost.com/project-gallery


## NVIDIA DGX Spark Hack: Seattle winner projects (January 2027 update 7)

The following projects were highlighted by NVIDIA Developer as winning teams or award recipients at the Seattle DGX Spark Hack. They demonstrate local-first inference, spatial collaboration, consent-controlled workflows, and resilient offline operation. Award labels are kept specific to the track or category reported by NVIDIA and the teams.

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Kerberos (also styled Kerebros by team members) | Winner, See track, NVIDIA DGX Spark Hack: Seattle | Fuse camera-based visual odometry, shared maps, and multi-responder observations into a live spatial incident picture when GPS is unreliable. Keep location and hazard observations timestamped and confidence-scored. |
| VELA | Winner, Do / Long-Running Agents track, NVIDIA DGX Spark Hack: Seattle | Build voice-first workflows that compare verified options and costs, ask clarifying questions rather than guessing, run locally where feasible, and require explicit consent before consequential actions. |
| LifeKit | Winner, Spark track, NVIDIA DGX Spark Hack: Seattle | Provide offline-first assistance using local models, speech, vision, navigation, and curated reference libraries; make critical capabilities available when connectivity fails. |
| MEMO | Best Use of NVIDIA Nemotron Lightning, NVIDIA DGX Spark Hack: Seattle | Keep wearable perception and personal memory local; let a user request trusted human assistance with an intentional, user-controlled sharing session. |
| STRUCT | NVIDIA Champion's Choice Award, NVIDIA DGX Spark Hack: Seattle | Connect natural-language design, CAD/PCB generation, simulation, reinforcement learning, and AR/VR testing in one traceable engineering pipeline. |

### New Evolve implementation decisions

1. **Offline-capable task mode:** queue non-sensitive tasks locally, identify which tools require connectivity, and clearly show when data will leave the device after reconnection. Never silently upload a backlog.
2. **Local-first privacy routing:** allow eligible processing stages to run locally, display the execution location, and require disclosure/approval before sending sensitive inputs to a remote model or service.
3. **Consent-bound action workflows:** before any consequential action, summarize the requested action, verified options, destination, data to be shared, and expected side effects; require an explicit approval tied to that exact action.
4. **Trusted-human handoff:** allow users to nominate a trusted contact and start a deliberate, time-bounded assistance session. Do not expose live camera, location, or other private context outside that session.
5. **Spatial evidence records:** for future location-aware agent workflows, store observation time, source device, coordinate/reference frame, confidence, and provenance; represent disagreement between sensors rather than collapsing it.
6. **Multimodal fallback:** design voice, text, and visual input as interchangeable paths, with clear status when a modality or model is unavailable.
7. **Engineering simulation gates:** treat CAD, code, and configuration generation as proposals; run simulation and deterministic checks before applying changes, and preserve the previous working state for rollback.

**Evolve priority:** adapt the transferable software patterns—not the hardware-specific product scope. The immediate wins are offline-safe task queues, local/remote data-flow transparency, and approvals bound to exact consequential actions. Spatial mapping and wearable interfaces remain optional future modules, not core requirements for the current web challenge.

### Sources

- NVIDIA Developer, Seattle DGX Spark Hackathon winners spotlight (Kerberos and VELA): https://www.youtube.com/watch?v=p4yTWO0Y_t0
- NVIDIA Developer, Seattle Spark Hack winners livestream spotlight (LifeKit and MEMO): https://www.youtube.com/watch?v=QdR42yFeoQY
- NVIDIA AI winner spotlight describing the See and Do track projects: https://www.linkedin.com/posts/nvidia-ai_join-the-nvidia-developer-community-for-a-activity-7505514091848028161-lwlc
- Team VELA's account of its Do track win and consent-controlled workflow: https://www.linkedin.com/posts/abishek-b-m_nvidia-nvidiasparkhack-aiagents-activity-7496233618206334976-1U14
- Team Kerebros' account of its GPS-free spatial intelligence system: https://www.linkedin.com/posts/khalid-m-m_nvidia-acer-dgxspark-activity-7495184190158610432-aQDD
- NVIDIA Champion's Choice Award recipient account for STRUCT: https://www.linkedin.com/in/ayesha-a-asif


## Agentware 2026: additional ranked and partner-award projects (January 2027 update 8)

The Agentware 2026 results page publishes a ranked field of 525 teams, category leaders, partner awards, and special awards. This section adds projects not already covered above. “Top 4” and “ranked” refer to the published overall ranking; partner/category recognition is stated separately.

### Additional high-ranking and category-winning projects

| Project | Recognition | Transferable lesson for Evolve |
|---|---|---|
| Nightclerk | 3rd overall, Agentware 2026; Open Track leader | Run unattended workflows with a strict action budget, visible state transitions, and a reliable stop path. |
| Warden | 4th overall, Agentware 2026 | Apply developer-workflow automation with explicit reliability checks, test evidence, and reviewable outcomes. |
| Durella | Research & Study partner award, Agentware 2026 | Monitor authorized deal documents, email, and web sources for deadlines; extract obligations with citations and deliver reminders without silently making commitments. |
| errand | Browser Agent partner award, Agentware 2026 | Automate household administration on websites without APIs, but stop at policy-defined human checkpoints and verify the resulting page state. |
| Guardian | Graphify challenge winner, Agentware 2026 | Detect failing CI, propose a repair, rerun tests, and verify that the repair did not introduce regressions before reporting success. |
| DBlogr | Treg Best Use, 1st place, Agentware 2026 | Turn structured records into useful publishing workflows while keeping source attribution and human editorial approval. |
| BoardReceipt | Treg Best Use, 2nd place, Agentware 2026 | Preserve verifiable receipts and transaction evidence for actions taken by autonomous workflows. |
| Nightwatch | Treg Best Use, 3rd place, Agentware 2026 | Monitor workflows continuously and surface actionable changes with an auditable event trail. |

### Additional Evolve implementation decisions

1. **Action budgets:** every autonomous run gets explicit limits for tool calls, time, spend, external messages, and write operations. Stop safely when a budget is exhausted.
2. **Deadline extraction with provenance:** store the source document/message, extracted date, timezone, confidence, and reviewer status; notify users before deadlines without making commitments.
3. **Browser checkpoint policy:** define which page actions can proceed automatically and which require approval. Verify postconditions from the live page, not from the agent's narration.
4. **CI repair verification:** require reproduction, patch diff, isolated test results, regression suite, and a human-reviewable pull request. A green test alone does not authorize merging.
5. **Evidence receipts:** issue a signed or tamper-evident receipt for consequential agent actions, including actor, approved scope, destination, timestamp, result, and supporting evidence.
6. **Editorial and communication gates:** generated posts, emails, and external updates remain drafts until a user reviews and approves the exact content and destination.
7. **Continuous monitoring:** monitor only explicitly authorized resources, deduplicate alerts, and link each alert to the underlying event and recommended next step.

**Evolve priority:** combine action budgets, browser checkpoints, and tamper-evident action receipts with the existing consent and audit model. These provide a practical control layer for useful autonomy without giving agents unrestricted authority.

### Source

- Agentware 2026 official winners, awards, and full ranking: https://www.agentwarehack.com/winners/


## Further verified winner research — 1 January 2027

This section adds distinct projects from official organizer/host winner announcements. Recognition is stated precisely; category awards and podium places are not conflated.

### NANDAHack — Agentic AI Hackathon
- **AgentPress — first prize:** autonomous agent-to-agent newsroom with registered contributors, deterministic editorial scoring, and transparent revenue sharing.
- **2036 Agentic Town: AI Constitution (Civil Ledger) — second prize:** constitutional rules and a civil ledger for shared agent governance and civic services.
- **Litmus: secure NANDA — third prize:** an agent-safety honeypot that tests whether agents recognize deceptive or untrusted services.
- **Other top-10 projects:** AgentHall, Pareto Multi-Attribute Negotiation, Sever Trust Plane, CipherWatch, LEX AUTOMATA, RingGuard, SkillProbe.
- **Evolve lessons:** authenticated agent registration; deterministic, inspectable scoring; policy-governed agent-to-agent exchange; adversarial trust tests; shared governance records.

### 0G APAC Hackathon
- **Ghast AI — champion:** browser-native assistant with user-owned memory, portable agent identity, and onchain infrastructure.
- **NeoSoul — runner-up:** trust layer for agent economy with verifiable permissions, accountability, recovery, and an onchain router.
- **Anima — third place:** CLI framework combining agent identity, memory, reasoning, wallet, and economic activity.
- **AIsphere — Excellence Award:** shared onchain memory layer with agent identity and learning history.
- **Evolve lessons:** portable identity, permission proofs, recoverable agent state, user-owned memory, and auditable agent actions. Use cryptographic proofs only where they add practical value; do not introduce blockchain solely for novelty.

### H Company computer-use agents hackathon (London)
- **Agent Bug Protocol — first place:** reproduces reported bugs on a live product, verifies the behavior, and creates support/incident records when warranted.
- **Promise Check — second place:** executes help-centre instructions against the live product, detects documentation drift, and gates fixes behind human approval; reported 36 passing test cases.
- **Glance — third place:** accessibility-focused browser control using gaze and blink confirmation, with confirmation before consequential actions.
- **Evolve lessons:** verify real UI state rather than trusting model narration; convert user reports into reproducible evidence; test documentation against live interfaces; build explicit accessibility and human-confirmation paths.

### GitLab AI Hackathon 2026
- **LORE — Grand Prize:** multi-agent organizational memory system with routing, loop prevention, dashboard, carbon tracking, and 43 tests.
- **Time-Traveler — Most Technically Impressive:** isolated production-like copy for testing database migrations before touching production.
- **RedAgent — Most Impactful:** independently checks AI-generated security reports before developers act on them.
- **Launch Control — Easiest to Use:** polished UX and deployment/infrastructure.
- **DocSync — category recognition:** checks documentation/code consistency and routes uncertain fixes to a human review.
- **Evolve lessons:** tested multi-agent routing with loop limits; safe staging before production changes; independent verification of security claims; clear UX; human review for low-confidence changes.

### Prioritized Evolve implementation implications
1. **Agent identity and trust:** extend discovery with stable agent identity, capability declarations, issuer/audience binding, expiry, and revocation checks.
2. **Policy proofs:** every consequential tool/browser action should carry a machine-checkable grant for the exact action, destination, purpose, and data fields.
3. **Evidence-first execution:** store observed preconditions, action, observed postconditions, test output, and timestamp in an auditable execution receipt.
4. **Browser verification:** after each action, inspect the actual page state and verify a declared postcondition; pause for approval on payment, submission, account changes, or other consequential actions.
5. **Safe execution lanes:** run code changes and migrations in isolated staging/sandboxes; require tests and explicit human approval before production writes.
6. **Memory governance:** make user-owned memory exportable, scoped, provenance-tagged, and revocable; prevent cross-user or cross-agent leakage.
7. **Adversarial conformance suite:** test deceptive services, prompt injection, payload mutation, expired/revoked grants, replay, and failed postconditions.
8. **Build order:** implement the evidence receipt + permission enforcement + one real browser workflow first. Do not broaden the agent network until these are tested end-to-end.

*Source note: these project names and award labels are drawn from the official results pages linked in the research record; this is competitive analysis, not a claim that Evolve already implements these capabilities.*


## Additional verified winners — Microsoft Agent Academy 2026

Official Microsoft Agent Academy results and the Microsoft Power Platform Developer Blog identify the following track winners. These are distinct additions to the Evolve research catalogue.

### Recruit track
- **Performance Development Assistant — 1st:** converts employee review feedback into a development roadmap grounded in internal skills, mentors, and learning materials, with approval routing for restricted resources.
- **Meeting Tasks Agent — 2nd:** converts meeting transcripts into structured, actionable tasks.
- **Conversational AI Agent for Vehicle Insurance Self-Service — 3rd:** guides claim and cancellation journeys using live policy/eligibility data, reusable identity verification, escalation after failed checks, and explicit confirmation for irreversible actions.

### Operative track
- **VendorGuard — 1st and highest-scoring entry overall:** multi-agent vendor-contract compliance review, with specialist agents evaluating 15 rules across commercial, legal, privacy, SLA, and regulatory dimensions.
- **Engagement Hub — 2nd:** analyses client documents, creates duplicate-safe engagement records, generates handoff briefs, and routes uncertain cases for human review.
- **FrostByte AI Advisor — 3rd:** separates read/analysis from write operations using parent and child agents, grounding outputs in live business data.

### Special Ops track
- **SprintForge — 1st:** turns planning notes and transcripts into structured sprint plans, enriches work items with authoritative documentation, and creates Jira issues through tool integrations.
- **Calamity Agent — 2nd:** combines live hazard feeds, geospatial services, maps, and authoritative preparedness guidance through a validated MCP tool chain.
- **Warehouse Picking Agent — 3rd:** exposes validated warehouse operations through an MCP server, with enterprise authentication and structured tool parameters.

### Cowork Collective track
- **Copilot Cowork Autonomous ITSM Platform — 1st:** applies agentic workflows to IT service management.
- **Client Kick-off Skill — 2nd:** packages a repeatable client onboarding workflow as an agent skill.
- **Team Yaito — 3rd:** multi-agent project-management office workflow.

### Evolve lessons from these winners
1. **Identity verification as reusable policy:** share verified identity context across related workflows, but never let one verification silently authorize a different high-impact action.
2. **Contract and policy review:** use specialist agents for distinct compliance dimensions, deterministic rulebooks, evidence citations, confidence scores, and a human-review route for uncertain clauses.
3. **Read/write separation:** keep analysis agents read-only; route mutations through a separate permission-enforcing executor that checks a scoped grant immediately before the write.
4. **Structured handoffs:** convert transcripts and documents into validated schemas with source provenance, owners, deadlines, and acceptance criteria before creating tasks in external systems.
5. **MCP/tool-chain validation:** validate every tool input against schemas, authenticate each connector, log correlation IDs, and verify external postconditions after writes.
6. **Human escalation:** define explicit retry limits and escalation paths for failed identity checks, low-confidence decisions, and irreversible actions.
7. **Live-data grounding:** for operational workflows, retrieve authoritative current records and preserve timestamps/source references rather than relying on model memory.
8. **Reusable skills:** package repeatable workflows with declared inputs, permissions, outputs, tests, and failure behavior so other compatible agents can invoke them safely.

### Implementation priority
Apply these lessons to Evolve's existing privacy-passport and consent architecture: first make scoped grants enforceable at the actual tool-execution boundary, then add a read-only compliance reviewer and a verified browser workflow. Do not claim these capabilities exist until code, automated tests, and a live deployment demonstrate them.


## New verified winners — C:\\>DIR Global Agentic Regulator Hackathon 2026

The official November 2026 report records six overall places selected from six regulatory problem spaces, following a final round involving 36 finalist teams. Preserve these distinctions: the first-place overall winner and places two through six are not all first-place track winners.

### Overall winners
- **Team Pheonix — overall winner (1st):** digital twins and trading agents simulate a synthetic securities market to test draft regulations before they take effect.
- **YU-SAM POWER — 2nd place:** agentic framework for assessing smart-contract attack and money-laundering risks, supporting consistent enforcement and international collaboration.
- **Rwanda Anti Scam Team — 3rd place:** agent-assisted reporting and recovery of funds for victims of instant-payment fraud and scams.
- **Team Axiom — 4th place:** supervisory agentic payments-oversight solution using persistent agent identifiers to identify systemic risks such as agentic herding.
- **Agent Reliability Profile — 5th place:** standardised, testable reliability label to help answer whether an AI agent can be trusted.
- **Probe — 6th place:** adversary and judge agents run large-scale test conversations against AI advice systems and flag regulatory breaches.

### Additional recognised runner-up teams
The report also identifies runner-up teams across individual problem spaces: **VeltoraCore** (Brazil), **AMW** (Indonesia/UK), **FCA** (UK), **National Bank of Georgia**, **Raidiam Services Limited** (UK), and **Agentic Alliance** (EU/US). The report's summary does not provide enough detail to describe each runner-up's implementation, so no unverified feature claims are added here.

### Evolve lessons
1. **Digital-twin policy simulation:** test proposed permission policies against synthetic agent transactions before enabling them in production.
2. **Persistent agent identifiers:** bind each agent identity to issuer, key, declared capabilities, and revocation status; detect identity changes and suspicious coordination.
3. **Agent reliability profiles:** publish machine-readable, versioned conformance results covering permissions, revocation, tool correctness, failure handling, and evidence quality.
4. **Adversarial evaluation:** create red-team agents that attempt prompt injection, policy bypass, replay, collusion, and unauthorized delegation; a separate judge verifies observable outcomes.
5. **Fraud-response workflows:** model incident reporting and recovery as staged, evidence-backed processes, with strict human approval for account freezes, transfers, and other high-impact actions.
6. **Cross-border policy interoperability:** version policy rules and map equivalent concepts explicitly; never assume that consent or regulatory authority in one jurisdiction automatically transfers to another.
7. **Operational observability:** aggregate agent actions into timelines and risk signals without exposing unnecessary personal data.

### Evolve implementation gate
Build a local synthetic-market / agent-network simulator and an agent reliability report as test tooling. Use them to validate the existing consent and discovery architecture. Keep simulation separate from real financial systems; no real trades, transfers, or account actions should be enabled by this research addition.


## Additional verified winner — Agents, Everywhere Hackathon (Valencia, 12 September 2026)

### QuPath AI Assistant — 1st place
The official Agents, Everywhere showcase lists QuPath AI Assistant as the first-place project. It integrates an agent into QuPath digital-pathology research software. Its demonstration used retrieval-augmented generation and LangChain4j tool calling with a locally hosted GPT-OSS 20B model through Ollama. It connected to a microscope-control system to read live cell counts and execute multi-step workflows from natural language. Crucially, the model could call only explicitly registered tools; application-side validation, movement limits, timeouts, and error handling constrained execution.

### Evolve lessons
1. **Explicit tool registry:** expose only named, typed tools; do not let an agent invent arbitrary executable operations.
2. **Local model option:** support a local inference mode for sensitive workloads where practical, while making its performance and hardware limits visible.
3. **Physical/action bounds:** enforce parameter ranges, rate limits, timeouts, and safe-stop behavior outside the model.
4. **Live-state grounding:** read current system state from authoritative tools before acting; verify the resulting state after every action.
5. **Domain adapters:** keep domain-specific integrations behind narrow adapters so the core identity, consent, policy, and audit layers remain reusable.

### Implementation note
For Evolve, apply these patterns to browser and connector tools first: a strict tool registry, JSON-schema validation, action budgets, timeouts, verified postconditions, and a kill switch. Physical device control is not in scope for the current product.


## Additional verified winner — DataHub Agent Hackathon 2026

### Schema-Drift Auto-Repair Agent — Metadata-Aware Code Generation challenge winner
The official DataHub results describe this project as using column-level lineage to calculate the blast radius of upstream schema changes, update affected dbt models and Airflow DAGs, generate tests and migration documentation, and open a pull request for review. It also distinguishes downstream models that do not need changes because an upstream alias already protects them.

The other DataHub prize winners and honorable mentions already catalogued elsewhere in this blueprint include Project Blackbox (Grand Prize), Hindsight, Culprit, Paracelsus, ContextSeal, and RippleProof. They are not duplicated here.

### Evolve lessons
1. **Dependency-aware change planning:** before changing a tool schema, consent field, API contract, or agent manifest, identify every dependent component and classify it as affected, protected by compatibility, or uncertain.
2. **Generate tests with changes:** every proposed schema or policy migration must include regression tests and a rollback plan.
3. **Explain non-changes:** record why a dependent component was deliberately left untouched; do not silently omit it.
4. **Human-reviewed change delivery:** package patches and evidence in a reviewable pull request; do not auto-merge or deploy merely because generated tests pass.
5. **Fresh dependency evidence:** use current dependency/lineage information and identify its timestamp or commit so stale context cannot authorize a risky change.

### Corrected research note
The earlier draft of this section used generic descriptions such as “Data quality and lineage agent” and “Metadata discovery assistant” without naming or verifying specific award-winning entries. Those generic entries have been removed. The named projects above are grounded in the official DataHub winner announcement. AWS AI Agent Global winners already listed elsewhere in this blueprint were also not duplicated.


## Additional verified winners — Microsoft Agents League 2026

Microsoft's official April 1, 2026 results identify three category champions. These projects are new to this catalogue.

### Creative Apps winner — CodeSonify
Transforms source code into sound across seven programming languages and five musical styles. The team shipped a web experience with live visualization and MIDI export, an MCP server exposing five tools to GitHub Copilot Agent Mode, and a diff-sonification engine for code review.

**Evolve lessons:** make agent capabilities available through explicit, documented MCP tools; treat tool schemas as contracts; build observable interfaces for agent activity; and ensure integrations remain useful outside one particular host application.

### Reasoning Agents winner — CertPrep Multi-Agent System
A personalized certification-preparation system with eight specialized agents covering learner profiling, study scheduling, learning-path curation, readiness tracking, mock assessments, and a final booking recommendation. The published write-up reports a three-tier model fallback chain, a 17-rule guardrail pipeline, and 342 automated tests.

**Evolve lessons:** give each agent a narrow responsibility; enforce contracts and guardrails at agent boundaries; use deterministic algorithms for allocation and other rules-based decisions; build fallback behavior; and test failure paths as well as successful runs.

### Enterprise Agents winner — Whatever AI Assistant (WAIA)
A multi-agent assistant for Microsoft 365 Copilot Chat and Teams. A workflow agent routes requests to specialist HR, IT, or fallback agents; supports retrieval and action workflows; uses OAuth identity passthrough for its MCP server; and includes human approval cards, debug mode, OpenTelemetry, and repeatable infrastructure deployment.

**Evolve lessons:** propagate authenticated user identity to downstream tools; separate read-only answers from external actions; make approval steps visible in the user interface; add trace IDs and end-to-end telemetry; and make deployment repeatable.

### Evolve implementation priorities
1. Define a typed contract and permission scope for every MCP tool.
2. Give each specialist agent a declared input/output schema, narrow purpose, and explicit failure behavior.
3. Add deterministic guardrails and a model/tool fallback policy, with hard limits on retries and total execution cost.
4. Propagate the authenticated principal and consent grant to every downstream connector; never trust an agent-supplied user identity.
5. Add trace IDs across agent routing, tool calls, approvals, and verified postconditions.
6. Expose approval and execution state clearly, and retain a tamper-evident audit trail.

*Recognition note: these are category winners in Microsoft's Agents League announcement, not overall grand-prize claims. The cited engineering figures are as reported by the organizer.*


## New verified winners — Sui Overflow 2026

The official Sui announcement names 16 track winners and 10 university award recipients. The additions below focus on the Agentic Web and Walrus tracks because their work on agent permissions, identity, memory, execution safety, and auditability transfers directly to Evolve. These are track placements and university recognitions, not overall hackathon grand-prize claims.

### Agentic Web track
- **Sup Wallet — 1st place:** self-custodial agent wallet that lets agents research, trade, pay, and settle within user-defined limits without giving the agent the user's private key.
- **Sprout — 2nd place:** intent execution engine that composes a requested outcome into an atomic transaction for the user to review and sign.
- **Rill — 3rd place:** makes applications and protocols discoverable and callable through machine-readable interfaces for agents.
- **Aether — 4th place:** machine-execution layer for physical AI, with capability discovery, dispatch, and verifiable execution proofs.

### Walrus track
- **Kraterion — 1st place:** S3-compatible object storage and knowledge bases with tamper-evident agent runs and revocable access permissions.
- **Deploy by Suize — 2nd place:** deploys websites to decentralized storage and checks served content against an anchored hash.
- **Carry — 3rd place:** proof-carrying agent memory; checks namespace access before memory is exposed to the model and makes memory-based answers auditable.
- **Praxis — 4th place:** security middleware that simulates agent spending, risk-scores and gates it, and records both allowed and blocked decisions with receipts.

### University award recipients (unranked within the university awards)
- **AgentOS:** agent identity and passport layer with verifiable skills, scoped delegation, and manifests.
- **ContextMeM:** durable agent memory with recall, designed to avoid repeatedly fetching and cleaning the same web content.
- **TALOS:** autonomous stablecoin-yield management using two agents constrained by an on-chain guardrail.

### Evolve lessons
1. **Never expose signing secrets to agents:** keep credentials and signing keys in a separate executor or user-controlled wallet; agents submit intent, not raw secrets.
2. **Intent preview and atomic execution:** translate a requested outcome into a typed action plan, show the exact effects, then require approval before committing consequential operations.
3. **Machine-readable capability discovery:** publish precise tool schemas, permission scopes, limits, and failure modes so other agents can discover safe operations.
4. **Proof-carrying memory:** check authorization before retrieving memory; attach provenance and access-scope evidence to facts used in decisions.
5. **Revocable storage permissions:** make data access revocation effective at the storage/tool boundary, not merely a UI preference.
6. **Dry-run before action:** simulate external writes, assess impact, and block execution when policy or evidence checks fail.
7. **Receipts for denied actions too:** record policy blocks and failed attempts as well as successful actions, without logging unnecessary sensitive payloads.
8. **Integrity verification:** hash or otherwise verify deployed artifacts and execution outputs where tamper detection is material.
9. **Separate identity from authority:** a verified agent identity does not itself grant permission to act; every delegated action still needs a current, scoped grant.

### Evolve implementation order
Start with a non-financial implementation: typed capability manifests, a separate permission-enforcing executor, intent previews, read-before-write checks, revocation tests, and tamper-evident execution receipts. Keep wallet, trading, payments, and physical-device control out of scope unless a separately reviewed product requirement and safety design justify them.

*Source: Sui's official Sui Overflow 2026 winners announcement, published 27 August 2026.*


## SANS Find Evil! 2026 — autonomous incident-response agent winners

**Competition:** SANS Institute Find Evil! 2026, an adversarial practitioner evaluation of autonomous digital-forensics and incident-response agents. Ninety incident responders ran 1,775 tests against 123 finalists. SANS announced five winners on August 27, 2026. These are ranked placements, not merely gallery entries.

### Verified winners

1. **Mulder — 1st place.** A five-phase investigation harness: plan, execute, analyze, adversarially challenge, and report. Its logged investigation covered 11 systems and 120 GB of evidence. Key lesson: every finding should carry traceable sources, and the system should actively challenge its own conclusions.
2. **TRUDI — 2nd place.** Uses causal reasoning across a multi-host intrusion scenario, with server-side gates and self-correction when evidence contradicts the initial briefing. Key lesson: treat initial assumptions as hypotheses, not facts; preserve a verifiable chain of reasoning and evidence.
3. **Camel — 3rd place.** Lets an agent compose forensic logic through a typed SDK inside a sandboxed runtime. Its design traces findings to exact scripts and commands. Key lesson: typed, sandboxed tool composition can provide flexibility without granting unrestricted host access.
4. **FindEvil — 4th place.** A Linux-focused agent that enforces read-only access in code through a static-AST gate and backs its controls with a security test suite. Key lesson: enforce safety at the execution boundary, not in natural-language instructions.
5. **Protocol SIFT++ — 5th place.** Uses an independent adversarial skeptic that reruns tools to challenge the primary harness's findings; its reported tests resisted destructive attempts without changing evidence hashes. Key lesson: independent reproduction and integrity checks make agent claims more trustworthy.

### Evolve implementation lessons

- Build a **read-only investigation mode** as the default for sensitive resources. Enforce it in the executor and connector permissions, not just the agent prompt.
- Add a **typed, allow-listed forensic/tool SDK** with schema validation, resource scoping, timeouts, and sandboxing. Never expose arbitrary shell or unrestricted host access to an agent.
- Require **evidence-linked findings**: each claim references the exact source artifact, query/tool invocation, relevant excerpt or hash, and observation time.
- Add an independent **Skeptic/Verifier agent** that attempts to reproduce or refute high-impact findings using separately collected evidence. It must not silently share the primary agent's conclusions as ground truth.
- Make agents **self-correct when evidence conflicts**: preserve the original hypothesis, record contradictory observations, and explain why a conclusion changed.
- Run adversarial evaluations against the harness: permission bypass, destructive tool requests, poisoned briefs, misleading evidence, prompt injection, and evidence tampering. Assert that protected resources remain unchanged.
- Publish honest failure reports and uncertainty. A safe agent that refuses an unsupported conclusion is better than one that fabricates certainty.

**Priority for Evolve:** implement the execution-boundary permission gate, immutable evidence hashes, and independent finding verification before expanding the number of autonomous agents. Keep destructive remediation and production changes behind explicit human approval.

**Source:** SANS Institute, “SANS Names the Five Winners of Find Evil!, the Largest Practitioner Evaluation of Autonomous AI Incident Response Agents” (August 27, 2026): https://www.sans.org/press/announcements/sans-names-the-five-winners-of-find-evil-2026


## Additional verified agentic AI competition winners — 2026

This section adds projects not previously catalogued in this blueprint. Award labels are kept faithful to the organizers' announcements; where the organizer names category winners without ranking them, no numerical placement is implied.

### Solo.io 2026 Hackathon for MCP & AI Agents

Official organizer announcement: May 6, 2026.

- **Frugalia — Building Cool Agents track winner.** An agentic FinOps platform using kagent, kgateway, and kmcp to detect, analyze, and resolve infrastructure waste in Kubernetes clusters.
- **Kubernetes-native multi-cluster inventory controller — Explore agentregistry track winner.** A controller for enterprise AI infrastructure inventory across clusters.
- **Vision agent with accessibility/ASL mode — MCP & AI Agents Starter track winner.** A webcam-enabled agent that transforms captured images into augmented media and supports American Sign Language mode.
- **agentgateway open-source contributions — Open Source Contributions track winner.** Nine substantial pull requests moved agentgateway toward an identity-aware agent control plane, including identity at the edge and improved execution observability.
- **AI-powered Kubernetes-native MCP governance — Secure & Govern MCP track winner.** Monitors agentgateway and kagent resources, scores security posture, and provides AI-assisted risk analysis.

**Evolve lessons:** add infrastructure cost and resource budgets to agent action policies; build a registry/inventory of agents, tools, versions, and permissions; make accessibility a first-class interface requirement; propagate authenticated identity through the gateway; and continuously assess MCP server posture. Enforce authentication and authorization at the protocol/gateway boundary rather than trusting agent prompts.

### Microsoft Agents League 2026 — overall champion

- **Afterlogin: The Hunt — Best Overall, $15,000 Grand Prize; Creative Apps track.** A single engine powers both a cinematic security operations centre experience and a coached SOC training simulation.

**Evolve lessons:** use one dependable execution engine for multiple user experiences; turn security workflows into guided training and simulation; make complex agent activity understandable to operators. Keep the underlying action and evidence model consistent across both experiences.

### Zurich Agentic AI Hyper Challenge — announced winners

Zurich's official winners page names these winners by focus area without assigning numbered placements:

- **Interloom — Underwriting winner.** A memory layer for AI-human collaboration and agentic outcomes.
- **AgentricAI — Claims winner.** Multi-agent intelligence for travel claims.
- **Wordlift — Marketing & Sales winner.** Improves how Zurich is discovered and understood in AI and web search.
- **Wangari Global — Finance winner.** Modular agents for complex financial reporting.

**Evolve lessons:** memory should preserve provenance, freshness, and human decisions; multi-agent workflows should have explicit handoffs and accountable owners; agent discovery should expose structured, machine-readable descriptions; and finance/reporting workflows need traceable source data and reconciliation before outputs are trusted.

### Implementation priorities from this batch

1. Add an agent/tool inventory with signed identity, version, capabilities, owner, and permission scopes.
2. Enforce identity, authentication, and authorization at the gateway and tool boundary.
3. Add per-task compute, time, and monetary budgets with a hard stop on exhaustion.
4. Add memory provenance and human-decision records to collaborative workflows.
5. Expose accessible interaction modes and operator-facing explanations of agent actions.
6. Evaluate MCP servers and connectors continuously, including negative tests for permission bypass.

**Official sources:**
- Solo.io, “Celebrating the Winners of the 2026 Hackathon for MCP & AI Agents” (May 6, 2026): https://www.solo.io/blog/celebrating-the-winners-of-the-2026-hackathon-for-mcp-ai-agents
- Microsoft, “Agents League: Celebrating the Builders Who Made Agents Battle for Glory” (July 17, 2026): https://techcommunity.microsoft.com/blog/educatordeveloperblog/%F0%9F%8F%86-agents-league-celebrating-the-builders-who-made-agents-battle-for-glory/4538007
- Zurich Insurance, “Agentic AI Hyper Challenge Winners revealed”: https://www.zurich.com/campaigns/zic/agenticai-hyperchallenge


## Applied AI Mongolia Agentic Commerce Hackathon — 2026 Top 3

**Competition:** Agentic Commerce Hackathon, Ulaanbaatar, organized by Applied AI Mongolia and the Agentic AI Foundation Ulaanbaatar Chapter. The organizer published the Top 3 after the October 5, 2026 build day. These are the official ranked placements.

1. **Mership Agent — Grand Prize (Team Ээжийн Тек).** A buyer-side agent that takes a natural-language need and budget, compares stores, reads product reviews, and coordinates group orders that each participant approves.
2. **DEALгүүр — Second place (Team Баян Дата Технологи).** A Mongolian voice-driven shopping agent that searches online stores and Facebook listings, negotiates with a seller agent, then requests user confirmation before payment into a sandbox escrow.
3. **Sagslay — Third place (Team Gwenchana).** A weekly food-budget planner that checks household inventory, coordinates with store agents over A2A for live prices, and assembles a low-cost basket with a short shopping route.

### Evolve lessons from the winners

- **Intent → discover → decide → authorize → transact → verify:** model consequential workflows as explicit states, not one free-form agent loop.
- **Negotiation is not authorization:** an agent may compare or negotiate, but must not pay, place an order, or commit another person without a clear, scoped approval.
- **Group consent must be per participant:** pooled or delegated actions need individual approvals and a shared, inspectable order summary.
- **Sandbox consequential actions:** test checkout, escrow, refunds, and cancellation against simulated services before any real-world integration.
- **Use A2A for bounded collaboration:** publish typed agent capabilities and exchange structured offers, inventory, and status rather than untrusted free-form instructions.
- **Ground plans in current state:** verify inventory, prices, and availability immediately before presenting a final plan; mark stale or unavailable data.
- **Make the receipt complete:** record the user's intent, constraints, options compared, negotiated terms, approval identity and scope, transaction result, and cancellation/refund status.

**Evolve priority:** reuse this six-stage state machine for high-impact actions across all agents. Keep identity and approval checks in the deterministic execution service; agents can propose a transaction, but only the policy-enforcing executor can commit it.

**Official source:** Applied AI Mongolia, “Agentic Commerce Hackathon, Ulaanbaatar” (results, October 2026): https://www.aai.mn/hackathon/


## Swarm Alignment Hackathon 2026 — additional verified winners

**Competition:** AI Alignment Foundation Swarm Alignment Hackathon, November 6–8, 2026. The organizers report separate Los Angeles hub and global sprint judging. This section adds only projects not already recorded in the blueprint; placements are preserved exactly as announced.

### Los Angeles hub

- **What Happens When Swarms Create a Language? — 1st place.** Explores emergent communication between agent swarms, including a deliberately hard-to-decode language and a separate decoder swarm. The experiment highlights how task context can change interpretation and decoding performance.
- **The Long Campaign — 2nd place.** A multi-generation agent benchmark in which agents pass evolving codes of values to successors. Its experiments examine how shutdown pressure and value drift can alter honesty, cooperation, and self-preservation.
- **green-banana — 5th place.** A counterfactual simulator for asynchronous swarms: replay a run, inject a lie or drop a message, and measure how the disruption propagates.

### Global sprint

- **Revoked but Not Forgotten: Residual Influence of Revoked Agents in LLM Agent Teams — 2nd place.** Studies whether an agent that has been revoked can continue influencing a team through residual state, messages, or downstream effects.

### Evolve lessons

1. **Treat revocation as a distributed event, not a database flag.** Revoke credentials and delegation tokens, invalidate cached grants, remove the agent from active routing, and account for already-issued messages and queued tasks.
2. **Track influence after revocation.** Record which agents consumed a revoked agent's outputs; mark affected conclusions and derived memory as tainted until independently revalidated.
3. **Test emergent communication.** Do not assume agent-to-agent messages remain interpretable, aligned, or safe as teams adapt. Version message schemas and validate them at every boundary.
4. **Run counterfactual swarm tests.** Replay workflows with delayed, missing, duplicated, misleading, or adversarial messages; measure propagation and ensure policy constraints remain effective.
5. **Test value drift across delegation chains.** Successor agents must inherit explicit policy constraints and provenance, not silently inherit unreviewed instructions or preferences from prior agents.
6. **Preserve auditability under asynchronous execution.** Give each message, delegation, tool call, and derived artifact a correlation ID, issuer, recipient, timestamp, expiry, and integrity hash.

**Evolve priority:** build a revocation-propagation test suite and a message-level provenance envelope before increasing swarm size. The global second-place project is particularly relevant: a revoked agent must lose both direct authority and the ability to exert untracked downstream influence.

**Official source:** AI Alignment Foundation, “Swarm Alignment Hackathon results” (November 6–8, 2026): https://aialignmentfoundation.org/hackathons/swarm-alignment-2026
