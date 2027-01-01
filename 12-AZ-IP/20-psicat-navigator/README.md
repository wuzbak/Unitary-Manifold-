# PsiCat
## Product 20 — PsiCat Navigator (Quantum Cat interface; legacy OX-compatible)

> "Ask the repository. Keep the gates visible. Keep the governance boundary explicit. PsiCat is the application OX was supposed to become."

- **Folder:** `12-AZ-IP/20-psicat-navigator/`
- **Version:** `v23.2`
- **Local URL:** `http://127.0.0.1:8020/ox-navigator.html`
- **Model transport:** self-hosted sovereign local model lane is primary; `stealth/ox-alpha` via OpenRouter is optional compatibility-only fallback
- **API endpoints:** `/api/psicat`, `/api/psicat/status`, `/api/psicat/identity`, `/api/psicat/policy`, `/api/psicat/runtime`, `/api/psicat/program`, `/api/psicat/program-office`, `/api/psicat/control-tower`, `/api/psicat/sync-checks`, `/api/psicat/benchmarks`, `/api/psicat/testing-stack`, `/api/psicat/training-architecture`, `/api/psicat/arc-agi`, `/api/psicat/training-dataset`, `/api/psicat/training-curation`, `/api/psicat/context-scaffold`, `/api/psicat/ast-context-records`, `/api/psicat/mlflow-manifests`, `/api/psicat/open-science-registry`, `/api/psicat/open-weight-acquisition`, `/api/psicat/training-framework-stack`, `/api/psicat/competitive-benchmarks`, `/api/psicat/dual-lane-master-sprint`, `/api/psicat/three-lane-intensive-sprint`, `/api/psicat/continuous-learning`, `/api/psicat/performance-lane`, `/api/psicat/training-execution-queue`, `/api/psicat/training-execution-bundle`, `/api/psicat/lane-e-runtime-profiles`, `/api/psicat/lane-progress-ledgers`, `/api/psicat/training-cycle`, `/api/psicat/performance-gate-evaluate`, `/api/psicat/training-challenge-pack`, `/api/psicat/benchmark-corpora`, `/api/psicat/stage-a-receipts`, `/api/psicat/stage-b-receipts`, `/api/psicat/stage-c-receipts`, `/api/psicat/stage-d-receipts`, `/api/psicat/stage-e-receipts`, `/api/psicat/replacement-readiness`, `/api/psicat/frontier-readiness`, `/api/psicat/review-packet`, `/api/psicat/targeted-rigor-sprint`, `/api/psicat/spc-phase0-packet`, `/api/psicat/spc-phase1-baseline`, `/api/psicat/spc-phase2-applied-pressure`, `/api/psicat/spc-phase3-live-readiness`, `/api/psicat/achievement-benchmark-promotion-sprint`, `/api/psicat/heavy-lane`, `/api/psicat/model-board`, `/api/psicat/hardware-board`, `/api/psicat/kernel-runtime`, `/api/psicat/kernel-receipts`, `/api/psicat/kernel-benchmarks`, `/api/psicat/kernel-gate`, `/api/psicat/kernel-risk`, `/api/psicat/kernel-escalation`, `/api/psicat/kernel-governance`, `/api/psicat/kernel-batch-plan`, `/api/psicat/compactification-sanity`, `/api/psicat/compactification-ingest`, `/api/psicat/topology-adjacent`, `/api/psicat/execution-board`, `/api/psicat/convergence-charter`, `/api/psicat/masterclass-execution`, `/api/psicat/swarm-observatory`, `/api/psicat/branch-convergence`, `/api/psicat/branch-convergence-review`, `/api/psicat/swarm-analyze`, `/api/psicat/validation-resilience`, `/api/psicat/benchmark-artifacts`, `/api/psicat/training-artifacts`, `/api/psicat/promotion-packet`, `/api/psicat/local-execution/status`, `/api/psicat/local-execution/run`, `/api/agentToolkit`, `/api/agentInvoke`, `/api/agentOrchestrate`
- **Memory + telemetry endpoints:** `/api/psicat/memory`, `/api/psicat/memory-geometry`, `/api/psicat/telemetry`
- **Program endpoints note:** use the `/api/psicat/program*` and readiness/benchmark endpoints listed in the canonical **API endpoints** line above.
- **Session memory:** active browser session in `localStorage` key `merlin_active_session` (50-message cap) plus file-backed multi-tier PsiCat memory profiles with contradiction tracking and telemetry continuity
- **Temperature range:** `0.0`–`1.0`
- **Sub-tools:** Interrogator + Flashcard Trainer
- **External test/report intake:** [`../psicat-external-intake/`](../psicat-external-intake/) (unreviewed submissions are evidence, not canonical tests)
- **Rebrand label:** `REBRAND-2026-09-PSICAT`
- **Legal separation notice:** [`../BRAND_SEPARATION_NOTICE_PSICAT.md`](../BRAND_SEPARATION_NOTICE_PSICAT.md)
- **Internal identity policy:** product/legal name is **PsiCat**; internal steward-facing persona for ThomasCory remains **Merlin**.
- **Webspace bridge module:** `ox_navigator/integrations/webspace_bridge.py` persists shared investigation state in `9-INFRASTRUCTURE/psicat_state.json` and exposes governed receive/send helper routes for dossier and training-packet exchange.

---

## Start here (short → deep)

1. [`PSICAT_SMART_ROADMAP.md`](./PSICAT_SMART_ROADMAP.md) (one-page plan)
2. [`../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`](../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md) (canonical convergence charter and completion map)
3. [`PSICAT_EXECUTION_BOARD.md`](./PSICAT_EXECUTION_BOARD.md) (immediate tasks + blockers + Sprint CL blunt board)
4. [`PSICAT_VALIDATION_RESILIENCE_PACKET.md`](./PSICAT_VALIDATION_RESILIENCE_PACKET.md) (repo-size mitigation + CodeQL scope-reduction doctrine)
5. [`PSICAT_FRONTIER_ROADMAP.md`](./PSICAT_FRONTIER_ROADMAP.md) (full execution roadmap)
6. [`PSICAT_THREE_LANE_INTENSIVE_SPRINT.md`](./PSICAT_THREE_LANE_INTENSIVE_SPRINT.md) (apps/tools + books/articles + adversarial growth + continuous learning)
7. [`PSICAT_SPC_EXPERT_ACCELERATION_MASTER_PLAN.md`](./PSICAT_SPC_EXPERT_ACCELERATION_MASTER_PLAN.md) (immediate three-phase parallel expert uplift for SPC operations)
8. [`PSICAT_SPC_BENCHMARK_GATES.md`](./PSICAT_SPC_BENCHMARK_GATES.md) (hard fail conditions + promotion gates + evidence packet requirements)
9. [`training/training_execution/psicat_spc_phase0_execution_packet.json`](./training/training_execution/psicat_spc_phase0_execution_packet.json) (machine-readable immediate action board)
10. [`training/training_execution/psicat_spc_phase1_baseline_receipts.json`](./training/training_execution/psicat_spc_phase1_baseline_receipts.json) (first baseline batteries with hold/clear/demote ledger and gate verdict)
11. [`training/training_execution/psicat_spc_phase1_baseline_diff.json`](./training/training_execution/psicat_spc_phase1_baseline_diff.json) (delta report vs prior baseline run)
12. [`PSICAT_PROGRAM.md`](./PSICAT_PROGRAM.md) (implemented surfaces + ledger)

This order is optimized for people who need to read quickly, understand clearly, and then verify details.

Related reading outside this product folder:
- [`post-319-s04e022-merlin-where-we-are-and-where-we-are-going.md`](../../../7-OUTREACH/substack/posts/post-319-s04e022-merlin-where-we-are-and-where-we-are-going.md)

---

## What PsiCat is

- A standalone AI-powered interface for the Unitary Manifold repository and AxiomZero platform.
- PsiCat Navigator is the canonical product label; legacy OX naming/endpoints remain for compatibility.
- A gate-aware interface that keeps epistemic status visible in answers, follow-ups, and citations.
- A local product folder bundling UI, Python engine, hidden machine-readable tooling endpoints, and tests.
- A study-and-navigation layer that still includes the Interrogator and Flashcard Trainer.

Before binding its local HTTP server, Navigator prepares optional pure navigation
metadata and the existing parameter-pure symbolic reduction check. Benchmark
navigation warmup shares one directory-discovery snapshot across its queries,
instead of repeatedly scanning the whole repository. Each graph still validates
source stats; live requests rediscover paths and refresh changed source records.
This startup optimization does not skip preparation, precompute gate verdicts,
relax the browser's readiness deadline, or certify Windows startup.

The `/api/psicat/tori-transformer` endpoint exposes Product 43's geometry
sample and optional synthetic training demo. Geometry accepts an even
`head_dim` up to 1024 and computes only the returned bias sample (at most
8-by-8).
The demo limits sequence length to 64 and vocabulary to 256, and caps steps
at 500. Invalid sizes return an error; demo output is not evidence of
real-corpus model quality.

## How PsiCat differs from the main Oracle

- The Oracle is the capstone synthesis engine for arbitrary human systems.
- PsiCat is repository-specific and physics-navigation oriented.
- The Oracle computes system analyses; PsiCat answers questions about pillars, tests, gates, falsifiers, and linked AxiomZero tools.
- The Oracle foregrounds Pentad synthesis; PsiCat foregrounds traceable retrieval-style navigation plus structured citations.
- PsiCat remains narrower than the Oracle, but broader than the old OX shell.

## OpenRouter integration

- The model identifier is `stealth/ox-alpha`.
- The API base is `https://openrouter.ai/api/v1`.
- The local Python client requires `OPENROUTER_API_KEY` **and** compatibility flag `MERLIN_ENABLE_OPENROUTER_COMPAT=1` for fallback usage.
- No real API key is stored in source.
- Missing-key behavior is explicit through `OxApiKeyMissingError`.
- OpenRouter is not the primary path; PsiCat defaults to sovereign local/offline-first behavior.

### Use an already installed local model

PsiCat can use an operator-run OpenAI-compatible server without downloading or
installing models itself. For example, start Ollama on the same computer,
install a model through Ollama's own controls, and obtain its exact name from
`ollama list`. In PowerShell, before starting PsiCat, configure the existing
local provider (replace the example name with the installed model name):

Quick local test on Windows from a checkout (no Product 45 installer kit; creates
a private `.venv`, installs `requirements.txt`, then open http://127.0.0.1:8020/):

```powershell
powershell -NoProfile -File .\start-local.ps1
```

```powershell
$env:MERLIN_LOCAL_SMALL_ENABLED = "1"
$env:MERLIN_LOCAL_SMALL_BASE_URL = "http://127.0.0.1:11434"
$env:MERLIN_LOCAL_SMALL_MODEL = "your-installed-model-name"
$env:MERLIN_LOCAL_SMALL_TIMEOUT_SECONDS = "600"
$env:MERLIN_ENABLE_OPENROUTER_COMPAT = "0"
cd 12-AZ-IP/20-psicat-navigator
python run.py --port 8020 --no-open
```

The server must provide `/v1/chat/completions`. Use a trusted loopback service:
the query and selected grounding are sent to the configured endpoint. The
`local_small` provider serves the medium lane and can also serve the heavy
lane; an independently configured `MERLIN_LOCAL_MEDIUM_*` provider takes
precedence for the heavy lane. Both accept `BASE_URL`, `MODEL`, `ENABLED`,
optional `CHAT_PATH`, and optional `TIMEOUT_SECONDS`. The timeout defaults to
30 seconds; it must be an integer from 1 to 1800 and sets HTTP operation
timeouts, not a total generation deadline. Invalid values make that provider
unavailable and are reported by `/api/psicat/runtime`. Larger CPU-only models
may still be too slow or exceed available memory. PsiCat does not verify the
weights installed by the external server, and model answers remain unverified
against the cited evidence. An unavailable or failed provider falls back to
deterministic retrieval; it does not automatically download a model or enable
the cloud compatibility provider.

### Local context integration (opt-in)

`MERLIN_LOCAL_CONTEXT_PARITY=1` sends the query pipeline's assembled role/content
messages to a configured self-hosted inference provider: persona, accumulated
learnings, geometric landmarks, typed retrieval scaffold, conversation summary
and history, and consented web context. Default OFF preserves the legacy
single grounded prompt; deterministic retrieval remains available without a
model. This adds no automatic local-model tool execution or memory-promotion
authority.

Enabling this flag shares more session context with the operator-configured
endpoint, which is not necessarily loopback. Review endpoint trust, user consent
and model capacity first. Structured transport accepts at most 64 messages and
48,000 content characters; malformed/over-budget context, request errors and
empty model output return an explicitly attributed deterministic fallback.
Character ceilings are not token-count guarantees, and context is not silently
truncated. `router_decision.local_context_transport` reports requested/actual
context mode and submitted/sent message counts without recording message text.
Sent counts describe the attempted transport, not proof of server receipt.

The [ecosystem integration master plan](../../docs/PSICAT_ECOSYSTEM_INTEGRATION_MASTER_PLAN.md)
defines the party method, existing owners, remaining contracts and staged
acceptance gates. This context tranche is not a complete Base44 migration,
verified model reasoning, browser-WASM runtime, or production deployment.
- OpenRouter compat only activates when router confidence is low and compatibility mode is explicitly enabled.

## PsiCat response contract

- Every response is normalized to:
  - body
  - `---`
  - `FOLLOWUPS:`
  - `Sources:`
- Every `/api/psicat` response now also returns:
  - `active_kernel` attribution (`kernel_id`, role, lane, provider variant)
  - `accumulated_learnings` (ranked memory/insight/contradiction injection ledger)
  - `context_scaffold` (typed boundary/lane/retrieval/AST/runtime packet used to scope the turn before generation)
  - `geometric_memory_map` (hyperbolic hierarchy, Riemannian focus weights, topological persistence loops)
  - `observatory_poll` (scheduled empirical tripwire polling status)

## Geometry-first and swarm-safe execution surfaces

### External science evidence and collaboration evaluation

`GET /api/psicat/open-science-registry` includes `science_evidence`.
Stanford HAI is a discovery index only: external findings are kept separate
from canonical repository claims. Primary paper, code, dataset, license,
revision, and limitation reviews are prerequisites to reuse; unknown rights
block adoption. No registry entry installs tools, downloads data, or trains
models automatically.

The local `ox_navigator.engine.merlin_science_evidence` evaluator accepts
paired recorded outputs or explicit caller-provided execution callbacks.
Its Merlin-only, single-LLM, and collaboration lanes receive equal **total**
allocations per task, including every participant, retry, and tool call.
Held-out answers are not passed to execution callbacks. Objective exact-JSON
scoring and independently verified execution artifacts are required; test
fixtures and self-attested receipts do not establish a model advantage.
The shipped benchmark remains **pending a real model run**.

The existing `/api/agentInvoke` surface exposes
`getMerlinScienceCollaborationBenchmarkSpec` and
`runMerlinScienceCollaborationBenchmark`. Calling either without arguments
returns the pending specification. Deterministic recorded-output
evaluation checks the engineering contract only and never unlocks adoption;
public JSON callers cannot supply a trusted receipt-verification callback.
The specification includes `science_external_source_calibration_v1`: public
Gardner citation/scope, MaleCNS count/reciprocity, and rights-boundary challenges.
Its answer keys are public and may be training-exposed; it is not a held-out
model benchmark and cannot establish model benefit.

Expansion eligibility is advisory, never deployment authorization. It
requires replayable measured benefit, reviewed artifact-specific rights and
provenance, verified resource capacity, and a human approval bound to the
evidence and benchmark. A passing software test is not scientific validation.
The separate offline neuroscience reproduction and its narrower scope are
documented in `4-IMPLICATIONS/brain/MALECNS_CONNECTOME_BRIDGE.md`.

- `GET /api/psicat/masterclass-execution` returns the integrated geometry-first, branch-aware, swarm-safe execution packet.
- `GET /api/psicat/spc-phase2-applied-pressure` returns the governed applied-pressure packet for all three SPC lanes, including decision-quality, false-confidence, traceability, replay, and observatory pressure blockers.
- `GET /api/psicat/spc-phase3-live-readiness` returns the integrated live-readiness packet, including consecutive clean-run checks, governance traceability review, and authority-tier posture.
- `GET /api/psicat/action-traceability` exposes the executable action-to-evolution residual audit/receipt surface and explicitly preserves non-closure routing when residual gates remain open.
- `GET /api/psicat/epistemic-policy` exposes the centralized claim-status policy used to keep runtime/UI/promotion language aligned with scientific gate state.
- `GET /api/psicat/repo-graph` and `GET /api/psicat/context-route` expose local-first structural repository mapping and deterministic context routing for low-waste retrieval.
- `GET /api/psicat/toroidal-geometry`, `GET /api/psicat/toroidal-navigation`, and `GET /api/psicat/repo-geodesic` expose the 🔵 adjacent-track toroidal non-smooth navigation core: exact Z₇₄ phase-lattice operators with S¹/Z₂ orbifold creases, hybrid-automaton crease detection over Merlin's existing lane/kernel/KB thresholds (primary decisions unchanged), BM25 pillar ranking, and weighted repo-graph geodesics. Design, measurements, and claims ledger: `PSICAT_TOROIDAL_NONSMOOTH_NAVIGATION.md`.
- `GET /api/psicat/webspace-provenance` (tool `getMerlinWebspaceProvenance`) audits the AxiomZero machine index v2 and Data Provenance page against the repository: chain/tree-hash recomputation with explicit conventions, count arithmetic, licence and version drift. Findings: `PSICAT_WEBSPACE_PROVENANCE.md`. Every steward note is preserved in `PSICAT_STEWARD_NOTES_LEDGER.md`.
- `GET /api/psicat/webspace-index` (tool `getMerlinWebspaceIndex`) reads the complete machine index rebuilt from the steward's PDF export, proves the copy exact by recomputing the published tree hash over 1,454 file digests, and reports SBOM flag integrity, backend auth/scope posture, schedule load and the 12/37 clock comparison.
- `GET /api/psicat/webspace-remediation` (tool `getMerlinWebspaceRemediation`) records steward-reported fixes as claims and verifies them only against a machine index generated after the report; it also ranks the 41 service-role functions with no detected login check into a reading order and lists the preconditions for widening PsiCat's webspace privileges.
- `GET /api/psicat/publication-audit` (tool `getMerlinPublicationAudit`) audits PsiCat's own PDF exports (Publications, Comic Shop, Knowledge Library) against the index's article list and the repository's live registry, and reports compiler faults in the PDFs. Its `corrections` list gives each flagged sentence with replacement wording built from the live registry at call time.
- Tool `inspectMerlinBraidReading` accepts a caller-supplied `pentad-rules/2`
  reading and flags missing roles, absent identifiable grounding, refusals and quarantine,
  degraded or unrecorded runs, incomplete verdicts and falsifiable objections,
  including objections merely asserted to be met. An assertion that a run was
  recorded is not verification of its history. It is an advisory, read-only intake check: it does not
  execute the five strands, verify sources or receipt history, authenticate
  the caller's data, or authorize publication. Its input is omitted from the
  tool replay artifact. The existing PhiCat retrieval ranker below is a
  different mechanism, not the webspace's five-role adjudication protocol.
  The dated public source export reports commit
  `97dafbb338600984f9c92e927abf31f6c0180244`; its browser reducer
  `src/lib/braid/pentadLocal.js` has SHA-256
  `b3dcb29973530f00f609ae21f8a428926443f82b2300d191f1849afff7fe028a`.
  A direct browser GET of the live origin on 2027-01-01 returned HTTP 200 and
  50,778,059 bytes with the same digest, confirming that the origin served
  these exact snapshot bytes at that time. Its metadata still declares the
  2026-12-28 generation and commit above; this does not establish that those
  files produced the currently served application bundle. In that snapshot a
  missing safety strand lowers completeness and confidence but does not
  necessarily lower the reported claim status, and an objection's supplied
  `met` flag is accepted by the reducer. Intake conservatively flags both
  cases rather than claiming the external implementation is fixed.
- `ox_navigator.engine.merlin_webspace_skills` compares exported
  `base44/agent-skills/*.md` bytes and their declared
  hashes with `src/lib/skills/bodies.json`. In the public export generated
  2026-12-28 at declared commit `97dafbb338600984f9c92e927abf31f6c0180244`,
  all 22 exported skill bodies matched their mirror; source hashes and
  mirror path/hash/size/count metadata also matched. The export retrieved
  2027-01-01 had SHA-256
  `12aae92b1a2c53b6819327e9e424148358659372364c2efafbe9606651c5e488`.
  This is snapshot
  consistency, not independent origin authentication, live-bundle parity,
  or evidence that any agent followed the skills. The checker reads text as
  data; it neither runs nor adopts those instructions. The same export's
  `src/lib/skills/emulators.js` contains six separately written portable
  prompt packs; it describes them as prompts rather than live models. Their
  equivalence to current agent configurations was not established by this
  mirror check.

  ```bash
  PYTHONPATH=12-AZ-IP/20-psicat-navigator python -m ox_navigator.engine.merlin_webspace_skills /path/to/machine-source.json
  ```

- `ox_navigator.engine.merlin_webspace_source_search` searches a local
  machine-source export for a single-line substring and reports bounded file
  and line references, per-result digest checks and coverage. It prints no
  source excerpts, executes no source and makes no live-deployment claim.
  The 2026-12-28 export supplied text for 4,394 of its 4,919 entries; eight
  text entries were marked redacted. A miss cannot establish absence from
  omitted or redacted content. The `searchMerlinWebspaceSnapshot` Navigator
  tool is disabled unless an operator sets `PSICAT_WEBSPACE_SOURCE_EXPORT`
  to a local export; callers cannot select a path. Configure it only with
  material whose file paths may be returned to tool callers. Queries are
  excluded from replay artifacts. This opt-in search does not automatically
  place results into prompts or change any agent's instructions.

  ```bash
  PYTHONPATH=12-AZ-IP/20-psicat-navigator python -m ox_navigator.engine.merlin_webspace_source_search /path/to/machine-source.json input_quarantined
  ```
- A newer webspace machine index is taken in with `python -m ox_navigator.engine.merlin_webspace_remediation <file> [--store]` (JSON, gzipped JSON or PDF export). It verifies the tree hash, reports what changed against the stored index and re-checks every register entry. `--store` refuses an unverified index and never overwrites a different one.
- `GET /api/psicat/toroidal-awareness` (read-only session trajectory and orientation), `GET /api/psicat/retrieval-eval` (labelled Jaccard vs BM25 vs RRF evaluation, plus opt-in `include_embedder` vs the local hashed n-gram embedder and opt-in `include_phicat` vs the PhiCat Protocol), `GET /api/psicat/semantic-embedder` (tool `getMerlinSemanticEmbedder`; local offline hashed-n-gram dense projector ranked against BM25-authoritative pillar retrieval — design and claims ledger: `PSICAT_SEMANTIC_EMBEDDER.md`), `GET /api/psicat/unitary-lab` (L1 Clarke-subgradient fitting on U(n) with Cayley retraction, compared with Procrustes), and `GET /api/psicat/phase-isa` (phase-index golden vectors; spec in `PSICAT_TOROIDAL_ISA_SPEC.md`) extend the 🔵 adjacent-track toroidal lane. Opt-in flags `MERLIN_TOROIDAL_CREASE_FUSION`, `MERLIN_BM25_PILLAR_RANKING`, `MERLIN_SEMANTIC_EMBEDDER_RANKING`, `MERLIN_PHICAT_PROTOCOL`, and `MERLIN_RRF_FUSION_RANKING` are OFF by default; `merlin_flag_ab.run_flag_ab()` measures them across all benchmark stages.
- `GET /api/psicat/grid-world` (tool `getMerlinGridWorld`) runs a bounded, deterministic text/grid event-simulation episode — no pixels, no video, no GPU: agents step on a bounded grid whose x-axis wraps toroidally and whose y-axis folds elastically, the same two boundary rules (`wrap`, `orbifold_fold`) already used on the Z₇₄ navigation lattice, generalised to an arbitrary grid size. Every step is reproducible from an integer `seed`; the response is an ASCII render plus a structured event log (`wrap`, `crease_impact`, `collision`). Design and honesty ledger: `PSICAT_GRID_WORLD.md`.
- `GET /api/psicat/navigation-grid-world` (tool `getMerlinNavigationDrivenGridWorld`) closes the loop between navigation and simulation: it reads the Navigator's own deterministic toroidal phase-sketch code for a query (`merlin_toroidal_router.build_toroidal_navigation_packet`, read-only, unchanged) and turns that code directly into the grid world's action sequence — the same routing computation viewed as a grid-world trajectory, with no separate randomness in between. Documented in `PSICAT_GRID_WORLD.md`.
- `GET /api/psicat/phicat-protocol` (tool `getMerlinPhiCatProtocol`) runs the PhiCat Protocol: a parallel, golden-ratio-weighted fusion of Merlin's four existing rankers (Jaccard, BM25, the hashed n-gram embedder, the toroidal phase sketch). All four strands are evaluated independently (no ranker depends on another's output); the per-query strand priority order is read out discontinuously from the query's own braid-bank residue on the Z₇₄ lattice, and each strand decays by powers of φ = (1+√5)/2 — the same golden-ratio constant used in Pillar 208's braid-lock Berry-phase derivation. A toroidal-distance "gravity" weight additionally pulls candidates whose phase-sketch code is lattice-near the query. The response also reports (read-only, zero network calls) whether a stronger local/compatible model is configured via `merlin_local_inference`'s existing provider registry. Opt-in flag `MERLIN_PHICAT_PROTOCOL` is OFF by default. Design, benchmarks, and honesty ledger: `PSICAT_PHICAT_PROTOCOL.md`.
- `GET /api/psicat/braided-gut-microbiome` (tool `getMerlinBraidedGutMicrobiome`) braids the Pillar 537 observable pair `(n_w, n_shadow) = (5, 7)` against its shadow-pair parent `(n_w, n_before) = (5, 6)` on the same Z₇₄ lattice, placing a left-hemisphere "cranial/observable" phase-sketch strand against a right-hemisphere "gut/parent" strand — the software analogue of Product 25's PhiCat Braid Finale hemisphere metaphor — and extends it with a third, published-taxonomy microbiome strand (Firmicutes, Bacteroidetes, Actinobacteria, Proteobacteria, Verrucomicrobia). Reports lattice "braid coherence" between strands plus Pillar 538's own ENS autonomy and embryological-link data. Adjacent track: a software locality bridge between two already-published modules, not a new physics or biological claim. Design and honesty ledger: `PSICAT_BRAIDED_GUT_MICROBIOME.md`.
- `GET /api/psicat/retrieval-eval` also exposes `MERLIN_RRF_FUSION_RANKING`, which wires the already-measured `rrf_all` Reciprocal Rank Fusion (Jaccard + BM25 + hashed embedder, `1/(k+rank)` with `k=60`) into **production** pillar ordering in `merlin_rag.retrieve_context` — previously `rrf_all` only existed inside the offline evaluation harness. Opt-in, OFF by default; `merlin_flag_ab.run_flag_ab()` benchmarks it as the `rrf_fusion` variant.
- `GET /api/psicat/formal-invariants` exposes the bounded formal non-regression registry and current machine-checked invariant results.
- `GET /api/psicat/resource-budget` exposes local-first resource ceilings, execution-class policy, and budget posture.
- `GET /api/psicat/behavioral-audit` exposes the deterministic applied-pressure/manipulation-resistance audit battery.
- `GET /api/psicat/consciousness-boundary` exposes the adjacent-track boundary map separating speculative consciousness modeling from hardgate truth claims.
- `GET /api/psicat/swarm-observatory` returns session-backed governance observability for swarm pressure, branch-review friction, drift alerts, and training-conversion targets.
- `GET /api/psicat/branch-convergence` returns the visible-branch convergence packet with working-tree state, dependency overlap, collision risk, and promotion-authority requirements.
- `POST /api/psicat/branch-convergence-review` validates whether intent, dependency, collision, and promotion evidence are complete enough for user-directed convergence review.
- `POST /api/psicat/swarm-analyze` classifies bounded event streams into routine, trusted internal swarm, suspicious coordinated pressure, quarantine, or hostile states.
- These surfaces are defensive and governance-oriented only: no offensive swarm behavior, third-party commandeering, or hidden external automation is permitted.
- The frontend renders follow-up chips and typed source cards from that structure.
- If a live model response omits the structure, PsiCat fills the gaps before rendering.
- This keeps the UI deterministic even when the model is imperfect.

## Hidden agent backend space

- `GET /api/agentToolkit` exposes discovery views: `index`, `domain`, `tool`, `full`, `state`.
- `GET /api/psicat/context-scaffold` exposes the typed architectural scaffold PsiCat assembles before a live answer.
- `GET /api/psicat/memory` exposes multi-tier memory state, contradictions, and recall audits.
- `GET /api/psicat/memory-geometry` exposes geometry-constrained memory landmarks (`hyperbolic_tree`, `riemannian_focus`, `topological_persistence`) for long-horizon recall diagnostics.
- `GET /api/psicat/telemetry` exposes recent run summaries for measurement and rollout gating.
- `GET /api/psicat/status` now returns `memory_profile_token`; cross-device resume via `X-PsiCat-Profile-Token` also requires `X-PsiCat-Profile-Key` matching server-side `MERLIN_PROFILE_SHARED_KEY`.
- `GET /api/psicat/program-office` exposes command authority, decision/risk ledgers, and squad ownership for replacement governance.
- `GET /api/psicat/control-tower` exposes live replacement readiness, drift alerts, trendlines, and fail-closed deployment eligibility.
- `GET /api/psicat/convergence-charter` exposes the approved execution-spine charter, completion maps, phases, and sanity rules for monorepo convergence work.
- `GET /api/psicat/identity` exposes canonical identity/alias and privileged-action verification policy.
- `GET /api/psicat/policy` exposes combined identity-trust and Sentinel enforcement policies.
- `GET /api/psicat/runtime` exposes Mythos/Astra contract, optimization priorities, and max-rigor execution graph.
- `GET /api/psicat/runtime` now also embeds the sovereign hardware architecture board so routing, proof-ops, and training topology stay in one runtime surface.
- `GET /api/psicat/local-execution/status` exposes allowlisted local execution policy, timeout caps, and fail-closed controls.
- `POST /api/psicat/local-execution/run` is an operator-only capability, separate from the publicly issued query-session handshake. Interpreter commands execute trusted code with the server process's permissions: an executable allowlist, timeout, and repository-contained working directory are **not an operating-system sandbox**. Keep the server loopback-bound unless deployment authentication, TLS, and network isolation are deliberately configured.
- Configure a strong independent `PSICAT_LOCAL_EXECUTION_TOKEN` through deployment secret storage and supply it in the `Authorization` header, using the format exercised by the local-execution endpoint tests. Unset, missing, or mismatched credentials deny execution; do not publish the token or place it in user-session receipts.
- Query URL crawling requires `websearch` consent and public HTTP(S) destinations. Public-web requests pin validated destination addresses and revalidate redirects; explicitly configured inference-provider endpoints retain their separate policy.
- `GET /api/psicat/benchmarks` exposes benchmark harness tracks and promotion gates.
- `GET /api/psicat/testing-stack` exposes the shared browser-testing doctrine, the AxiomZero Class A/B/C product split, and PsiCat’s integrated browser/API/AI-evaluation lanes in one machine-readable payload.
- `GET /api/psicat/training-architecture` exposes the full PsiCat training stack, dataset families, curriculum, and governed seed corpus manifest.
- `GET /api/psicat/arc-agi` exposes the ARC-AGI shadow-training, contamination-control, and benchmark-gating contract for PsiCat.
- `GET /api/psicat/training-dataset` exposes an actual JSONL-ready train/dev/test bundle plus benchmark records for export pipelines; validation failures return HTTP `422` with `ok: false`.
- `GET /api/psicat/training-dataset` accepts optional `include_ast_context=true` and `ast_file_limit=<n>` to inject deterministic AST-density and tool-definition training records.
- `GET /api/psicat/training-curation` exposes deterministic low-token curation, deduplication, structural-quality, and budget-gate metrics for the current export cycle; validation failures return HTTP `422` with `ok: false`.
- `GET /api/psicat/training-curation` accepts optional `include_ast_context=true` and `ast_file_limit=<n>` for AST-enriched curation cycles.
- `GET /api/psicat/ast-context-records` returns deterministic AST-context and tool-definition training records for direct inspection/export.
- `GET /api/psicat/mlflow-manifests` exposes MLflow-ready experiment manifests for SFT, preference optimization, and Stage B/C gate evaluations.
- `GET /api/psicat/mlflow-manifests` accepts optional `refresh_lane_e_profiles=true` to emit prerequisite commands that force fresh Lane E runtime profile recapture when generating training-artifact prerequisites.
- `GET /api/psicat/open-science-registry` exposes curated external open-science resources allowed for controlled augmentation.
- `GET /api/psicat/open-weight-acquisition` exposes machine-readable open-weight acquisition channels, scoring rubric, and sprint-cycle roster freeze policy.
- `GET /api/psicat/training-framework-stack` exposes governed framework categories for distributed scale, fine-tuning/alignment, and mechanistic learning, including fail-closed integration and branch-collision controls.
- `GET /api/psicat/competitive-benchmarks` exposes the competitive benchmark families PsiCat must clear before broader promotion.
- ARC-AGI is integrated as an abstraction/generalization shadow lane inside the training architecture, open-science registry, competitive benchmark plan, and held-out evaluation policy.
- ARC-AGI also appears in the active retained-training queue, challenge-pack prompts, execution-board priorities, and exported training-artifact bundle so the shadow lane stays operational instead of documentation-only.
- `GET /api/psicat/dual-lane-master-sprint` exposes the governed dual-lane (physics closure + PsiCat training) fail-closed sprint contract.
- `GET /api/psicat/three-lane-intensive-sprint` exposes the intensive apps/tools + books/articles + adversarial self-correction sprint contract, while the retained execution queue now also carries a formal proof-foundry lane for proof packets and bridge audits.
- `GET /api/psicat/continuous-learning` exposes governed between-session learning cadence, queue, and forbidden-action policy.
- `GET /api/psicat/performance-lane` exposes the dedicated throughput-optimization lane with hard speed gates, profiler-first workflow, ROI execution order, and local-first sovereignty constraints.
- `POST /api/psicat/performance-gate-evaluate` evaluates baseline vs candidate training receipts and returns pass/hold against Lane E throughput and regression gates.
- `GET /api/psicat/training-execution-queue` exposes the live retained-training queue state across applications/tools, books/articles, adversarial self-correction, the formal proof-foundry lane, and the performance lane.
- Retained receipts use their source-snapshot digest for freshness, including tracked nanosecond modification times and sizes, rather than comparing filesystem timestamps with the process clock. Legacy digest-less receipts retain fail-closed timestamp checks.
- `GET /api/psicat/training-execution-bundle` exposes the retained training execution bundle directly, including lane progress, challenge pack, execution-cycle snapshot, and Lane E runtime profile evidence payload.
- `GET /api/psicat/training-execution-bundle` accepts optional `refresh_lane_e_profiles=true` to force fresh Lane E runtime profile recapture in that bundle.
- `GET /api/psicat/lane-e-runtime-profiles` exposes Lane E runtime profile artifact metadata/payload directly, with optional `refresh` recapture mode (`true/false`).
- `GET /api/psicat/lane-progress-ledgers` exposes automated per-lane completion ledgers and recent retained receipts.
- `POST /api/psicat/training-cycle` executes queued multi-lane training work, including proof-foundry ingestion, and retains auditable receipts in PsiCat session memory.
- `POST /api/psicat/training-cycle` now also emits an automatic Lane E performance-gate verdict and promotion blockers derived from retained before/after performance receipts, and each Lane E receipt carries benchmark-evidence provenance (`stage_b/stage_c` capture, persisted profile reuse, or explicit fallback marker).
- `GET /api/psicat/training-artifacts` and retained training execution bundles now include Lane E runtime profile payload visibility so benchmark-evidence provenance is inspectable at bundle level.
- `GET /api/psicat/training-artifacts` accepts optional `refresh_lane_e_profiles=true` to force fresh Lane E runtime profile recapture in the embedded execution-bundle preview.
- `GET /api/psicat/training-artifacts` accepts optional `include_ast_context=true` and `ast_file_limit=<n>` to include AST-context density records inside the exported training dataset bundle.
- `GET /api/psicat/training-challenge-pack` converts retained receipts into deterministic follow-up drills, prioritizing stale or review-required work first.
- `GET /api/psicat/benchmark-corpora` exposes Stage A/B/C/D/E corpora directly, with stage selection support.
- `GET /api/psicat/stage-a-receipts` runs the self-hosted Stage A receipt set and returns comparable PsiCat/incumbent runs.
- `GET /api/psicat/stage-b-receipts` runs the self-hosted Stage B receipt set and returns comparable PsiCat/incumbent runs.
- `GET /api/psicat/stage-c-receipts` runs the self-hosted Stage C receipt set and returns comparable PsiCat/incumbent runs.
- `GET /api/psicat/stage-d-receipts` runs the self-hosted Stage D receipt set and returns comparable PsiCat/incumbent runs.
- `GET /api/psicat/stage-e-receipts` runs the self-hosted Stage E receipt set and returns comparable PsiCat/incumbent runs.
- `GET /api/psicat/replacement-readiness` turns the receipt set into a concrete readiness packet instead of an evidence-empty placeholder.
- Replacement-readiness packets now also carry `kernel_governance_packet`, `kernel_data_volume_strategy`, and `kernel_batch_plan` (including in nested packet payloads) so bounded batch-execution policy remains explicit during replacement decisions.
- `GET /api/psicat/frontier-readiness` merges sync checks, control-tower gates, benchmark cadence, and fail-closed promotion blockers in one packet.
- Frontier-readiness and execution-board packets now carry `kernel_escalation_packet` lane actions so blocker triage routes deterministically to benchmark, physics-compute, or validation-resilience lanes.
- Frontier-readiness and execution-board packets now also carry `kernel_governance_packet`, and kernel blocker rows reference its packet id for unified gate/risk/escalation traceability.
- Those packets also expose `kernel_data_volume_strategy` (including estimated batch count) so large-request triage is visible at board/frontier level.
- `GET /api/psicat/review-packet` consolidates Stage A→E receipts, failure reasons, blocker state, and longitudinal discipline into one canonical sprint review surface.
- Sprint-review packets now also expose `kernel_governance_packet`, `kernel_data_volume_strategy`, and `kernel_batch_plan`, and normalize open blocker linkage fields (`governance_packet_id`, `batch_plan_id`).
- `GET /api/psicat/targeted-rigor-sprint` executes a bounded full-rigor packet in one call (retained training cycle + Stage A→E receipts + frontier blockers) and reports fail-closed hold/clear verdict.
- Targeted-rigor sprint payloads now include `kernel_governance_packet` and `kernel_data_volume_strategy` so large-data batching posture stays explicit during sprint triage.
- Targeted-rigor sprint payloads also include `kernel_batch_plan` and kernel blocker `batch_plan_id` fields for deterministic batch-execution traceability.
- `GET /api/psicat/achievement-benchmark-promotion-sprint` consolidates what PsiCat has actually earned, the live benchmark posture, and the next appropriate promotion sprint without inflating promotion status.
- Achievement benchmark promotion sprint packets now also surface `kernel_governance_packet`, `kernel_data_volume_strategy`, and `kernel_batch_plan` at packet and benchmark-board levels, with kernel blocker linkage normalized in `frontier_open_blockers`.
- `GET /api/psicat/spc-phase0-packet` now validates the phase-0 execution packet schema and fails closed (`422`) when required governance fields are missing; backend artifact load/parse failures return `500`.
- `GET /api/psicat/spc-phase2-applied-pressure` translates the phase-1 lane evidence into supervised applied-pressure gates using the phase-0 thresholds for decision quality, false confidence, and traceability while preserving observatory incidents as blockers.
- `GET /api/psicat/spc-phase3-live-readiness` converts the phase-2 lane receipts into consecutive integrated-run checks and a governance traceability review before any live-readiness language advances.
- `GET /api/psicat/heavy-lane` exposes the heavy-lane benchmark pack, provider comparison, failure taxonomy, and tuning agenda for sovereign long-context work.
- `GET /api/psicat/model-board` exposes the runtime-tier shortlist, scoring board, and adaptation-vs-abandonment policy for sovereign model selection.
- `GET /api/psicat/hardware-board` exposes the sovereign hardware topology for compact routing, default reasoning, heavy-lane shadow work, training ablations, and Lean4 proof-operations.
- `GET /api/psicat/kernel-runtime` exposes backend detection, wavefront safety hints, and canonical kernel contract schema for compiled-kernel migration.
- `GET /api/psicat/kernel-receipts` runs deterministic parity receipts (NumPy reference with optional JAX lane) and fails closed when compiled lanes are unavailable or out-of-tolerance.
- `GET /api/psicat/kernel-benchmarks` exposes benchmark receipts for kernel hotspot lanes (`outer_bb_hotspot`, `kk_4x4_metric_block_hotspot`), including explicit parity/error metadata and measured timing surfaces.
- `GET /api/psicat/kernel-gate` exposes the unified kernel promotion gate packet that combines parity, benchmark error, and compactification sanity into pass/hold/fail-closed verdicts.
- `GET /api/psicat/kernel-risk` exposes compact triage metadata (`escalation_tier`, `lane_routing_hint`, `severity`, `health_score`, `failed_checks`, `remediation_actions`) for deterministic escalation and lane routing.
- `GET /api/psicat/kernel-escalation` exposes deterministic lane-action escalation packets derived from `kernel-risk`, including tier policy and review requirements.
- `GET /api/psicat/kernel-governance` exposes a unified governance packet that bundles kernel gate, risk, and escalation artifacts under one fail-closed policy contract.
- `GET /api/psicat/kernel-batch-plan` exposes bounded chunk planning metadata for large kernel requests before execution.
- Kernel governance surfaces enforce bounded execution contracts (`max_points=512`, `max_repeats=32`) so oversized requests are clamped into deterministic ranges instead of loop-heavy runaway workloads.
- Oversized requests now include explicit batch guidance (`estimated_batches_for_requested_points`, chunk policy) so large datasets are processed as bounded chunks rather than monolithic loops.
- `GET /api/psicat/compactification-sanity` validates compactification sanity against canonical epistemic files (`docs/mas_tracker.yml`, `FALLIBILITY.md`) and preserves open-gap visibility.
- `GET /api/psicat/compactification-ingest` exposes governed compactification-ingest policy and allowed execution surfaces.
- `POST /api/psicat/compactification-ingest` sanitizes incoming legacy payload keys into clean functional vectors and emits a receipt without executing tools.
- `GET /api/psicat/topology-adjacent` exposes the adjacent-only topology prototype board and explicit hardgate boundary note.
- `GET /api/psicat/execution-board` exposes the follow-on execution board with immediate tasks, blocker register, validation resilience, and Sprint CL blunt board.
- `GET /api/psicat/validation-resilience` exposes the dedicated validation resilience packet with repo-size mitigation actions, CodeQL scope-reduction phases, and fail-closed review doctrine.
- Validation-resilience packets also include `kernel_governance_packet`, `kernel_data_volume_strategy`, `kernel_batch_plan`, and blocker linkage fields (`governance_packet_id`, `batch_plan_id`) for deterministic escalation traceability.
- `GET /api/psicat/benchmark-artifacts` exports the receipts plus readiness state as a CI-friendly artifact bundle.
- Benchmark artifact bundles now include kernel governance and data-volume strategy snapshots for CI-visible gate/risk/escalation + batching traceability.
- Stage A benchmark artifacts now include `kernel_batch_plan` so CI exports carry the same bounded chunk-plan metadata as runtime surfaces.
- `GET /api/psicat/training-artifacts` exports the training architecture, competitive benchmark plan, open-science registry, Stage A baseline, and a retained training-execution bundle preview (including Lane E runtime profile evidence) as one governed bundle.
- `GET /api/psicat/promotion-packet` preserves the legacy promotion-packet contract while `replacement-readiness` exposes the new concrete receipt-backed surface.
- Program discovery includes `getPsiCatProgram*` runtime blueprint functions for charter, baseline, evaluation, rollout, and exit criteria.
- Mentorship sprint discovery surfaces are now first-class: `getPsiCatMentorshipSprintCharter`, `getPsiCatFacultyMatrix`, `getPsiCatKnowledgeTransferCycles`, `getPsiCatLibraryAndStudy`, `getPsiCatExchangeProtocol`, `getPsiCatMentorshipClosureContract`, `getPsiCatProofFirstClosureCharter`, `getPsiCatKawamuraBurdenLedger`, and `getPsiCatCrossReviewPacket`.
- `POST /api/agentInvoke` routes one safe tool call at a time.
- `POST /api/agentOrchestrate` executes bounded sequential tool chains with output threading plus fail-closed trajectory preflight contracts for high-risk chains.
- Toolkit entries include typed argument schema, capability class, risk level, and human-gate metadata; runtime now enforces tool allowlists and schema checks, and emits replay artifacts for invoke/orchestrate runs.
- New runtime tools include `empiricalObservatoryCheck` (DESI/JUNO/LiteBIRD kill-threshold checks) and `kernelPProofProbe` (gated Lean4 proof probing with safe fallback).

### Opt-in tool audit recovery

Set `MERLIN_TOOL_AUDIT_STORE_PATH` in the **Navigator server process environment**
to an absolute JSON file path on a durable local POSIX or Windows (NTFS) volume. For example, from
the product directory:

```bash
mkdir -p runtime
MERLIN_TOOL_AUDIT_STORE_PATH="$PWD/runtime/tool-audit.json" python run.py
```

Unset/empty means no new disk storage and unchanged tool responses. This is
separate from `MERLIN_MEMORY_STORE_PATH`; enabling session memory alone does not
retain tool-run receipts. Mount the same audit volume/path after restarting.
All calls through `merlin_tools.route_tool` (including existing invoke and
bounded orchestration paths) retain completed successful and denied receipts.
Local command execution paths that do not use this router are not covered.

Receipts contain a UUID, UTC start/finish times, allowlisted tool identifier
(`unknown` for unrecognized input), outcome, duration, human-gate requirement,
and fixed provider-independent component/schema provenance. They intentionally
omit arguments, argument names, results, errors, prompts, session/user identifiers,
provider credentials, and replay payloads. No identity, consent, or policy gate
is changed; a receipt grants no authority and cannot replay a tool.

On POSIX, new files are owner-only (0600). Windows ignores POSIX mode bits, so
privacy there depends on the containing directory's ACL (for example, a directory
under the operator's user profile). Writes use a locked read/validate/append,
same-directory staging file, file fsync, and atomic replacement; POSIX also fsyncs
the directory, which Python cannot do on Windows, so rename durability across power
loss there rests on NTFS metadata journaling.
Schema/version/unique-ID checks and a SHA-256 checksum reject corrupt history;
the checksum detects accidental damage, not malicious rewriting by a file owner.
Keep the directory private and outside version control. The adjacent `.lock`
file must stay on the same volume; POSIX `flock` or Windows `msvcrt` byte-range
locks (waiting while contended) coordinate cooperating processes, not external
editors or distributed/network filesystems. Other platforms fail closed with
`ToolAuditStoreError`.

For operator-only read recovery (no new HTTP endpoint), run from the product
directory with the same environment:

```bash
MERLIN_TOOL_AUDIT_STORE_PATH="$PWD/runtime/tool-audit.json" python -c \
  'from ox_navigator.engine.merlin_tool_audit_store import MerlinToolAuditStore; print(MerlinToolAuditStore.configured().read_records())'
```

A corrupt/unreadable file raises `ToolAuditStoreError`, never resets history,
and prevents subsequent routed execution during preflight. Preserve the damaged
file and restore a known-good operator backup; do not blindly retry side-effecting
tools. A write failure after execution is also surfaced as an error: disk commit
and tool side effects are **not** one transaction. A crash between execution and
receipt commit can leave an unrecorded outcome; this is completed-receipt recovery,
not exactly-once execution. History is unbounded and each append rewrites the file;
retention/rotation and backup are operator responsibilities.

Focused recovery validation:

```bash
python -m pytest tests/test_merlin_tool_audit_store.py -q
```

- The standalone implementation remains conservative, but its internal contracts are now audit-ready for tiered capability expansion.
- Cross-device Base44 entity semantics are not fully recreated here; the schema is exposed honestly as planned-but-not-implemented.

## PsiCat replacement program implementation

- The implementation ledger for the 13-point PsiCat replacement plan lives in `PSICAT_PROGRAM.md`.
- Runtime program artifacts are provided by `ox_navigator/engine/merlin_program.py`.
- Stage A benchmark prompts now ship in `ox_navigator/engine/merlin_benchmark.py`.
- Per-run telemetry and energy estimates now ship in `ox_navigator/engine/merlin_telemetry.py`.
- Browser and AI-evaluation doctrine now ships through `ox_navigator/engine/merlin_testing_stack.py`, `testing/psicat_prompt_contracts.json`, and `/api/psicat/testing-stack`.

## Stage A benchmark and measurement layer

- PsiCat now exposes a first-class Stage A benchmark corpus for parity capture before wider takeover.
- Each PsiCat run records latency, estimated tokens, estimated cost, estimated energy, routing lane, provider, provenance coverage, and memory/contradiction signals.
- Benchmark evaluation can score a response against PsiCat benchmark corpora using `evaluatePsiCatBenchmarkResponse`, with explicit stage selection available for Stage A/B/C scoring.
- Sustained head-to-head replacement gating is available through `evaluatePsiCatEmpiricalGate`, `runPsiCatStageAReceipts`, `getPsiCatReplacementReadiness`, and `getPsiCatStageAArtifacts`, while `/api/psicat/promotion-packet` remains the legacy compatibility view.
- `GET /api/psicat/control-tower` now includes mentorship-to-runtime closure checks with fail-closed completion logic and explicit evidence-required fields.
- CI artifact export: `python tools/export_merlin_stage_a_artifacts.py --limit 3 --output /tmp/merlin-stage-a-artifacts.json`.
- Training artifact export: `python tools/export_merlin_training_artifacts.py` (default output: `training/training_artifacts/training_artifacts.json`; optional `--refresh-lane-e-profiles` forces fresh Lane E runtime profile recapture in the embedded execution preview; optional `--include-ast-context --ast-file-limit <n>` injects deterministic AST-density training records).
- JSONL dataset export: `python tools/export_merlin_training_jsonl.py` (default output: `training/training_jsonl/`).
- JSONL dataset export supports deterministic AST enrichment via `--include-ast-context --ast-file-limit <n>`.
- MLflow manifest export: `python tools/export_merlin_mlflow_manifests.py` (default output: `training/mlflow_manifests/mlflow_manifests.json`; add `--refresh-lane-e-profiles` to force recapture-oriented prerequisite commands).
- Retained training execution export: `python tools/export_merlin_training_execution.py` (default output: `training/training_execution/three_lane_execution_bundle.json`; add `--refresh-lane-e-profiles` to force profile recapture).
- Lane E runtime profile export: `python tools/export_merlin_lane_e_runtime_profiles.py` (default output: `training/training_execution/lane_e_runtime_profiles.json`; add `--refresh` to force recapture).
- Lane E runtime benchmark profile artifact is persisted at `training/training_execution/lane_e_runtime_profiles.json` for cross-session evidence reuse.
- Dynamic batch sweep matrix runner: `python tools/run_psicat_dynamic_batch_sweeps.py --output /tmp/psicat-sweep.json` (generates baseline/candidate receipts aligned to Lane E speed targets and fail-closed gate checks).
- AST context export runner: `python tools/export_psicat_ast_context.py --output /tmp/psicat-ast-context.jsonl` (deterministic repository AST symbol loops plus AxiomZero tool-definition records for training ingestion).
- Training execution trace scanner: `python tools/check_training_execution_traces.py` (fail-closed scan for session traces/credential markers before commit).
- MLflow experiment receipt runner: `python tools/run_merlin_mlflow_experiment.py --experiment merlin_stage_b_shadow_eval --limit 3 --output /tmp/merlin-stage-b-receipts.json`.
- The benchmark contract is designed for side-by-side PsiCat vs incumbent comparisons on identical prompt sets.
- Stage A benchmark promotion gate runner: `python tools/run_merlin_stage_a_benchmarks.py --json` (fails closed if any critical benchmark or shadow field gate fails).
- CI lane: `.github/workflows/psicat-performance-gate.yml` runs the self-hosted Lane E batch-sweep matrix and triggers `POST /api/psicat/performance-gate-evaluate` on each PR/push.
- Stage B/C/D/E receipt runner: `python tools/run_merlin_stage_bc_benchmarks.py --stage stage_d --json`.
- Multi-stage replacement batteries now define Stage A→E acceptance tracks with sustained clean-window cadence checks for promotion discipline.
- Stage B/C/D/E corpora now include geometric-memory continuity, stress, and decommission-resilience lanes that require `geometric_memory_map` contract fields in benchmark evaluation.
- Control-tower and benchmark planning now expose geometric longitudinal acceptance policy and cadence checks alongside standard longitudinal replacement windows.
- Longitudinal acceptance windows are explicitly **non-overlapping** to avoid counting one streak multiple times as separate gate windows.

## Training architecture and competitive build-out

- PsiCat now exposes a governed training architecture covering repository-native QA, governance traces, tool-use alignment, adversarial counterexamples, and controlled open-science augmentation.
- The training architecture now includes a dedicated hardware/proof-operations family so PsiCat can study deployment topology and Lean review throughput without pretending the master theorem is already closed.
- PsiCat now generates actual train/dev/test JSONL-ready records plus Stage A/B/C benchmark JSONL corpora for downstream fine-tuning and evaluation jobs.
- PsiCat now emits MLflow-ready experiment manifests for supervised tuning, preference optimization, Stage B shadow evaluation, and Stage C agentic evaluation.
- Those manifests now point to runnable receipt commands rather than artifact-export placeholders, so Stage B/C tracking can execute governed benchmark jobs directly.
- The training architecture keeps open-weight adaptation primary; scratch pretraining remains conditional on open-weight saturation against target benchmark families.
- Competitive benchmark planning now explicitly covers repository grounding, scientific reasoning, agentic tool use, autonomous research, and safety/governance.
- External platforms such as Hugging Face Datasets, OpenML, UCI, Papers with Code, MLflow, AWS Open Data, NAIRR, and NASA are treated as curated augmentation lanes rather than replacements for repository-native provenance.

## Gate-badge extraction

- Responses are scanned for `HARDGATE`, `ADJACENT_TRACK`, `OPEN_GAP`, `ARCHITECTURE_LIMIT`, and `GOVERNANCE`.
- The parser preserves canonical gate order.
- Pillar references like `P4`, `P789`, and `Pillar 70-B` are extracted into integer lists.
- Lean4 mentions are surfaced through the `has_lean4` field.
- The extraction is intentionally lexical and conservative.

## Temperature control

- The standalone product default is `0.3`.
- The supported UI range is `0.0` to `1.0`.
- Low temperature is recommended for deterministic summaries.
- Higher temperature can help with brainstorming or question reformulation.
- The slider was patched from the reference asset to match the product requirement.

## Session history

- The Python session object keeps the latest twelve turns.
- The oldest turn is discarded when the history exceeds the cap.
- History is formatted as compact plain text for prompt continuity.
- The browser UI also keeps a clickable short history list.
- The cap exists to balance utility, prompt size, and reproducibility.
- Durable repository/user memory, contradiction events, and telemetry survive normal turn trimming.

## Included sub-tools

- Axiom Zero Interrogator is bundled in `ui/interrogator.html`.
- UM Flashcard Trainer is bundled in `ui/flashcard-trainer.html`.
- The Interrogator ships with a local copy of `interrogator-kb.json`.
- The Flashcard Trainer ships with a generated `flashcard-deck.json` sourced from the Python dataset.
- These sub-tools keep Product 20 useful even without a live API key.

## PsiCat Vite Web Workbench

Product 27 is a standalone Vite frontend workbench with native Product 20 tools for project inspection, curated scaffolding, loopback preview lifecycle, and production builds. Start and configure the separate app using [`../27-psicat-vite-web-workbench/README.md`](../27-psicat-vite-web-workbench/README.md). Product 20 only calls its configured loopback origin and stores the credential in the environment; it does not launch arbitrary Node commands.

The read-only tools are `getPsiCatViteWorkbenchStatus`, `listPsiCatViteProjects`, and `inspectPsiCatViteProject`. Project creation, preview start/stop, and builds require `human_gate_approved: true`. The workbench is a local developer tool—not an OS sandbox—and previews execute project code in the browser.

## Quick start

### With an API key
```bash
export OPENROUTER_API_KEY=your_openrouter_key
cd 12-AZ-IP/20-psicat-navigator
pip install -r requirements.txt
python run.py --port 8020 --no-open
```

### Without an API key
```bash
cd 12-AZ-IP/20-psicat-navigator
pip install -r requirements.txt
python run.py --port 8020 --no-open
```

- Without a key, the UI still loads and the offline sub-tools still work.
- Without a key, `/api/ox/status` reports the missing configuration.
- Without a key, `/api/ox` returns a clear configuration error.

## File structure

- `README.md` — long-form product guide
- `requirements.txt` — `numpy`, `scipy`, `sympy` (formal-proof bridge), `httpx`
- `run.py` — local launcher
- `ox_navigator/engine/constants.py` — canonical constants
- `ox_navigator/engine/gate_parser.py` — gate and pillar extraction
- `ox_navigator/engine/session.py` — session memory
- `ox_navigator/engine/client.py` — OpenRouter client
- `ox_navigator/engine/interrogator.py` — KB helpers
- `ox_navigator/engine/flashcard.py` — 60 hardcoded cards
- `ox_navigator/app/server.py` — static/UI/API server
- `ui/` — copied and patched web assets
- `tests/` — standalone pytest suite

## Python API reference

- `OxSession.add_turn(query, response)` stores one turn.
- `OxSession.get_history()` returns a copy of the in-memory list.
- `OxSession.clear()` removes all turns.
- `OxSession.to_prompt_context()` formats a transcript string.
- `extract_gate_badges(text)` returns a list of visible gate labels.
- `classify_response(text)` returns `gates`, `pillars`, and `has_lean4`.
- `OxClient(api_key=None, model=MODEL_ID)` creates the async client.
- `OxClient.query(prompt, temperature, session)` sends the chat call.
- `OxClient.check_status()` checks whether the target model appears in the models listing.
- `load_kb(path)` returns the Interrogator entry list.
- `search_kb(entries, query, mode="challenge")` performs a lightweight lexical search.
- `get_tension_map_data(entries)` builds `sigma` / `confidence` points.
- `load_flashcards()` returns the full 60-card deck.
- `filter_by_category(cards, category)` filters cards by category.
- `get_categories(cards)` returns the seven canonical categories.

## Environment setup

- Use Python 3.12+ when possible.
- Install dependencies with `pip install -r requirements.txt`.
- Set `OPENROUTER_API_KEY` in the environment rather than source code.
- Run `python run.py --port 8020 --no-open` from the product directory.
- Open `/ox-navigator.html`, `/interrogator.html`, or `/flashcard-trainer.html` in the browser.

## Example queries

1. Which pillar closes the Δm²₂₁ tension?
2. List all OPEN_GAP claims and their current σ tensions.
3. What Lean4 theorems cover winding number selection n_w=5?
4. Summarise the birefringence falsification conditions for LiteBIRD.
5. Which pillars address the CMB amplitude suppression (Admission 1)?
6. What is the difference between a hardgate pillar and an adjacent track?
7. Which tests cover the holographic entropy-area relation (Pillar 4)?
8. Explain the HILS governance boundary (SEPARATION.md).

## Notes by topic

- Note 001: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 002: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 003: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 004: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 005: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 006: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 007: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 008: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 009: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 010: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 011: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 012: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 013: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 014: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 015: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 016: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 017: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 018: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 019: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 020: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 021: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 022: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 023: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 024: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 025: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 026: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 027: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 028: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 029: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 030: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 031: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 032: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 033: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 034: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 035: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 036: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 037: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 038: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 039: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 040: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 041: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 042: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 043: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 044: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 045: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 046: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 047: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 048: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 049: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 050: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 051: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 052: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 053: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 054: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 055: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 056: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 057: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 058: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 059: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 060: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 061: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 062: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 063: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 064: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 065: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 066: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 067: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 068: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 069: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 070: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 071: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 072: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 073: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 074: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 075: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 076: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 077: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 078: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 079: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 080: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 081: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 082: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 083: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 084: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 085: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 086: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 087: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 088: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 089: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 090: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 091: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 092: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 093: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 094: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 095: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 096: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 097: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 098: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 099: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 100: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 101: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 102: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 103: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 104: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 105: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 106: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 107: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 108: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 109: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 110: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 111: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 112: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 113: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 114: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 115: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 116: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 117: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 118: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 119: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 120: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 121: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 122: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 123: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 124: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 125: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 126: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 127: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 128: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 129: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 130: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 131: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 132: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 133: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 134: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 135: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 136: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 137: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 138: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 139: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 140: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 141: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 142: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 143: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 144: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 145: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 146: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 147: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 148: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 149: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 150: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 151: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 152: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 153: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 154: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 155: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 156: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 157: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 158: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 159: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 160: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 161: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 162: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 163: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 164: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 165: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 166: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 167: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 168: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 169: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 170: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 171: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 172: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 173: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 174: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 175: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 176: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 177: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 178: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 179: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 180: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 181: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 182: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 183: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 184: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 185: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 186: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 187: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 188: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 189: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 190: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 191: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 192: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 193: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 194: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 195: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 196: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 197: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 198: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 199: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 200: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 201: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 202: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 203: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 204: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 205: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 206: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 207: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 208: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 209: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 210: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 211: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 212: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 213: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 214: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 215: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 216: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 217: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 218: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 219: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 220: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 221: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 222: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 223: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 224: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 225: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 226: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 227: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 228: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 229: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 230: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 231: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 232: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 233: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 234: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 235: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 236: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 237: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 238: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 239: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 240: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 241: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 242: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 243: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 244: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 245: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 246: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 247: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 248: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 249: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 250: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 251: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 252: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 253: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 254: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 255: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 256: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 257: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 258: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 259: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 260: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 261: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 262: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 263: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 264: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 265: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 266: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 267: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 268: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 269: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 270: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 271: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 272: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 273: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 274: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 275: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 276: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 277: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 278: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 279: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 280: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 281: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 282: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 283: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 284: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 285: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 286: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 287: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 288: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 289: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 290: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 291: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 292: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 293: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 294: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 295: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 296: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 297: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 298: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 299: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 300: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 301: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 302: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 303: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 304: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 305: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 306: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 307: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 308: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 309: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 310: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 311: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 312: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 313: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 314: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 315: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 316: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 317: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 318: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 319: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 320: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 321: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 322: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 323: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 324: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 325: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 326: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 327: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 328: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 329: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 330: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 331: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 332: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 333: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 334: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 335: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 336: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 337: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 338: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 339: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 340: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 341: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 342: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 343: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 344: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 345: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 346: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 347: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 348: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 349: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 350: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 351: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 352: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 353: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 354: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 355: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 356: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 357: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 358: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 359: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 360: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 361: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 362: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 363: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 364: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 365: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 366: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 367: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 368: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 369: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 370: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 371: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 372: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 373: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 374: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 375: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 376: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 377: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 378: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 379: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 380: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 381: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 382: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 383: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 384: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 385: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 386: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 387: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 388: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 389: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 390: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 391: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 392: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 393: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 394: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 395: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 396: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 397: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 398: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 399: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 400: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 401: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 402: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 403: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 404: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 405: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 406: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 407: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 408: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 409: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 410: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 411: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 412: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 413: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 414: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 415: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 416: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 417: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 418: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 419: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 420: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 421: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 422: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 423: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 424: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 425: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 426: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 427: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 428: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 429: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 430: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 431: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 432: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 433: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 434: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 435: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 436: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 437: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 438: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 439: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 440: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 441: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 442: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 443: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 444: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 445: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 446: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 447: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 448: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 449: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 450: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 451: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 452: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 453: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 454: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 455: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 456: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 457: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 458: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 459: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 460: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 461: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 462: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 463: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 464: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 465: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 466: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 467: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 468: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 469: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 470: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 471: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 472: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 473: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 474: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 475: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 476: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 477: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 478: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 479: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 480: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 481: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 482: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 483: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 484: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 485: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 486: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 487: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 488: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 489: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 490: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 491: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 492: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 493: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 494: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 495: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 496: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 497: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 498: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 499: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 500: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 501: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 502: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 503: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 504: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 505: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 506: The standalone OX Navigator keeps flashcard study flow explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 507: The standalone OX Navigator keeps pillar extraction explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 508: The standalone OX Navigator keeps Lean4 signaling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 509: The standalone OX Navigator keeps context-pack fallback explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 510: The standalone OX Navigator keeps local API behavior explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 511: The standalone OX Navigator keeps hardgate interpretation explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 512: The standalone OX Navigator keeps adjacent-track caution explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 513: The standalone OX Navigator keeps open-gap honesty explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 514: The standalone OX Navigator keeps architecture-limit disclosure explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 515: The standalone OX Navigator keeps governance boundary explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 516: The standalone OX Navigator keeps session history management explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 517: The standalone OX Navigator keeps temperature reproducibility explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 518: The standalone OX Navigator keeps OpenRouter secret handling explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 519: The standalone OX Navigator keeps static asset portability explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.
- Note 520: The standalone OX Navigator keeps interrogator usage explicit so Product 20 remains navigable, auditable, and honest about what is derived, adjacent, open, limited, or governance-scoped.

## Troubleshooting

- **Missing API key:** export `OPENROUTER_API_KEY` before launching `run.py`.
- **UI loads but live calls fail:** confirm the page is served by the local app and that `/api/ox` is reachable.
- **Interrogator returns no results:** try shorter lexical queries such as `birefringence`, `LiteBIRD`, or `dark energy`.
- **Flashcards look incomplete:** verify that `ui/flashcard-deck.json` exists beside the HTML file.
- **Tests fail unexpectedly:** run `python -m pytest tests/` from inside `12-AZ-IP/20-psicat-navigator/`.

## Governance reminder

- OX outputs are AI suggestions.
- Gate labels do not replace steward approval.
- The product exists to preserve epistemic boundaries, not blur them.
- The Interrogator and Flashcard Trainer reinforce the same boundary from different angles.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
