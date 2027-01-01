---
paper_id: 04-systems-engineering-01
category: systems-engineering
type: original-commissioned-whitepaper
title: "Evidence-Carrying Systems and Governed Execution"
version: 1
date: 2027-01-01
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
source_scope: "Checked-out mainline"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
original_work_provenance: "Newly synthesized original PsiCat paper; not a Substack rewrite."
---

# Evidence-Carrying Systems and Governed Execution

**A scoped systems-engineering entry paper for the Unitary Manifold repository**

**Date:** 2027-01-01  
**Edition:** PsiCat Whitepaper v1 · Series/Season One  
**Commission:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.  
**Provenance:** Newly synthesized for this whitepaper; this is not a Substack rewrite.

## Table of contents

- [The simple idea](#the-simple-idea)
- [1. Design goal](#1-design-goal-one-readable-execution-spine)
- [2. Stepwise architecture](#2-stepwise-architecture)
- [3. Evidence and status are different things](#3-evidence-and-status-are-different-things)
- [4. Canonical truth is not a branch count](#4-canonical-truth-is-not-a-branch-count)
- [5. Operational limitations](#5-operational-limitations)
- [6. Three gate certifications](#6-three-gate-certifications)
- [7. Reproducibility pointers](#7-reproducibility-pointers)
- [Glossary](#glossary)
- [Appendix A — Repository source register](#appendix-a--repository-source-register)
- [Appendix B — Further reading](#appendix-b--further-reading)
- [Appendix C — External sources](#appendix-c--external-sources)
- [Index](#index)

## The simple idea

Imagine a school science project. A student says, “My bridge held ten books.” That sentence is a claim. A photo of the bridge, a list of the books, and a record of the test are evidence. The teacher’s “approved” stamp is a status. None of those things is the bridge itself, and none proves that every bridge design will work.

Software systems need the same separation. A project can say a component is ready, show a test report, and still have an important question left unanswered. An **evidence-carrying system** keeps the claim, its sources, its checks, its current status, and its remaining limits together so another person can inspect what was actually established.

This paper describes that as a software and systems-engineering design pattern. It does **not** prove the Unitary Manifold’s speculative physics, certify a product for deployment, or turn repository tests into scientific confirmation.

## 1. Design goal: one readable execution spine

The repository’s [Execution Spine Convergence Charter](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md) aims to bring active artifacts, health checks, readiness, and promotion metadata into a common interface. Its canonical status chain includes `STATUS.md`, `FALLIBILITY.md`, `docs/CLAIM_MASTER_BOARD.md`, `docs/GATEKEEPER_SUMMARY.md`, `docs/TRUTH_LAYER.md`, and `9-INFRASTRUCTURE/um_live_status.json` ([“Canonical truth surfaces”](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md#canonical-truth-surfaces)).

The engineering objective is not to make every subsystem identical. It is to make unlike subsystems report enough shared context that a reviewer can tell what they are, what they did, what their evidence covers, and what they have not earned. The charter’s shared contract asks for:

- **Identity:** surface ID, surface kind, and lane.
- **State:** a current status and a plain-language summary.
- **Grounding:** canonical paths and sources.
- **Governance:** fail-closed rules, blockers, and compatibility boundaries.
- **Health:** named checks with results, details, and sources.
- **Promotion:** a distinct record of whether a next step is eligible and which gate applies.

The contract is an interface for disciplined reporting, not a truth machine. Correctly serializing a field called `status` cannot make its value scientifically true.

## 2. Stepwise architecture

### Step 1 — Establish the authority for each question

First decide which source governs which question. `STATUS.md` is a pillar and registry surface; `docs/TRUTH_LAYER.md` records derivation context, open tensions, falsifiers, and reassessments; `FALLIBILITY.md` is an epistemic boundary record. Product plans and execution boards help coordinate work, but the convergence charter explicitly rejects a competing local status authority.

“Source of truth” is therefore scoped. A benchmark receipt can be authoritative for what that benchmark run recorded; it cannot overrule the canonical physics status chain or certify a deployment. A test file can specify executable behavior; it does not become the full scientific claim register.

### Step 2 — Produce a bounded artifact

Run an operation with declared inputs, an identified lane, and a documented perimeter. Preserve the artifact and enough context to tell what generated it. In [Product 20’s execution board](../../../../12-AZ-IP/20-psicat-navigator/PSICAT_EXECUTION_BOARD.md), the integrated packet combines retained training-cycle receipts, Stage A–E benchmark receipts, a frontier-blocker check, and a merged hold/clear verdict. The board explicitly says this packet compresses evidence gathering; it does not grant promotion by itself.

That is a useful systems pattern: orchestration collects evidence and applies declared rules, while an authority surface remains responsible for the meaning of the result.

### Step 3 — Attach checks and sources

`src/infrastructure/execution_spine.py` implements the repository-native record. `ExecutionSpineRecord` carries `surface_id`, `surface_kind`, `lane`, `status`, `summary`, `canonical_paths`, `sources`, `governance`, `compatibility`, `health_checks`, and `promotion`. `ExecutionSpineHealthCheck` holds a check ID, boolean result, status, summary, details, and source paths. `build_fail_closed_governance()` makes fields such as epistemic label, promotion rule, optional-backend status, compatibility-only status, and residual blockers explicit.

The `repo_rel()` helpers also illustrate a small but important provenance safeguard: repository paths are normalized, symlink aliases can be resolved to canonical in-repository paths, and external paths are represented by a sanitized marker instead of leaking arbitrary absolute locations. A path is a pointer to inspect—not proof that the referenced material was read, executed, or independently validated.

### Step 4 — Keep test evidence separate from product status

`tests/test_execution_spine.py` tests the record’s round trip, default timestamp behavior, schema-version rejection, boolean parsing, and path handling. It also checks that Fermi–Hubbard and XDiag artifacts carry the shared execution-spine fields, including adjacent-track labels and `adjacent_only` promotion gates.

These are tests of contract behavior. They do not prove that the Fermi–Hubbard model describes nature, that an optional XDiag backend is installed or available in every environment, or that an artifact’s scientific interpretation is correct. The charter makes the same boundary explicit: optional backends must not be presented as guaranteed capabilities, and infrastructure work must not promote hardgate physics claims ([“Sanity rules”](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md#sanity-rules)).

### Step 5 — Evaluate, then state a status

Only after evidence is inspected should a status such as ready, hold, demote, open, or blocked be assigned under the relevant rules. Preserve the reason. Missing evidence is not a pass; a receipt that exists is not automatically a successful receipt; a successful test is not automatically a promotion.

The strongest example is often a receipt that says **not yet**. `src/core/action_to_evolution_traceability.py` labels its output a synthetic numerical traceability audit, reports `closure_earned: False` and `derivation_verified: False`, and disallows promotion language. Its receipt can be `RECEIPT_READY` because the *receipt structure and boundary checks* are present. That is not the same as the physics obligation being closed.

`src/core/action_to_evolution_derived_flow_certificate.py` is another instructive example. It collects symbolic-reduction, Euler–Lagrange matching, Ricci cross-check, and fixed-point evidence, while spelling out the verified perimeter and retaining `t_dynamics_derived_from_action: False`, `steward_promotion_required: True`, and `closure_earned: False`. A machine-readable certificate may report useful checks without silently converting a restricted result into a broader claim.

## 3. Evidence and status are different things

| Item | What it answers | What it does **not** establish | Repository example |
|---|---|---|---|
| **Canonical source of truth** | Which maintained record governs a claim or status question? | That every claim in the record is correct or experimentally confirmed. | Charter’s [canonical status chain](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md#canonical-truth-surfaces); `docs/TRUTH_LAYER.md`, `STATUS.md`, `FALLIBILITY.md`. |
| **Evidence artifact / receipt** | What inputs, outputs, checks, and observations were recorded for a bounded operation? | That the result passed, that the scope was complete, or that another authority approved it. | Product 20 `benchmarks/stage_b/receipts.json` and `stage_c/receipts.json`; execution-spine health checks. |
| **Status** | What decision or current posture follows under a named rule? | The underlying evidence itself or a guarantee beyond that rule’s scope. | Product 20’s go/hold/demote vocabulary; execution-spine `status` and `promotion` fields. |
| **Test** | Did this executable assertion pass in a particular environment and run? | Whole-repository clearance, scientific truth, production readiness, or external review. | `tests/test_execution_spine.py`; scoped commands in `proof/TIER_1_FORMAL.md`. |
| **External validation** | Has an independent or observational signal been obtained for the stated question? | More than the measurement, review, or deployment process actually covers. | Open observational/falsifier lanes in `docs/TRUTH_LAYER.md` and `STATUS.md`. |

The current Product 20 benchmark artifacts make the distinction concrete. In the checked-in Stage B and Stage C receipt files, top-level `ok: true` means the receipt-producing operation returned a structured result; each stage summary still records **0 passed, 6 failed**, and both `promotion_gate_pass` and `kernel_gate_pass` are `false`. The gate summary also preserves missing-kernel receipts and assignment mismatches. Reading only the top-level `ok` would invert the evidence.

The same principle applies to security and review coverage. Product 20’s [Validation Resilience Packet](../../../../12-AZ-IP/20-psicat-navigator/PSICAT_VALIDATION_RESILIENCE_PACKET.md) states that a skipped CodeQL run is not a completed security scan and that zero alerts from an incomplete scan do not establish clean clearance. A targeted test and a manual review can be useful compensating evidence while the missing signal remains visibly unresolved.

## 4. Canonical truth is not a branch count

This paper is grounded in the checked-out mainline at source revision `fbd745261575f539fa43a387a3096fe41cec90d3`. The worktree exposes local `main` and `origin/main`; `git ls-remote --heads origin` exposes 1,163 remote branch refs, and an open-PR query returned no rows. Those facts are not a comprehensive ingestion or reconciliation of the remote branches. No unmerged branch work is treated here as canonical, and none is cherry-picked or inferred from its name.

The paper therefore makes no claim that parallel work is absent. It says only that the inspected basis is the checked-out mainline and that remote branches have not been comprehensively ingested/reconciled. A branch ref is provenance context, not a review result. A future convergence process would need to inspect actual commits and changes, compare them with canonical surfaces, and record an explicit merge/reconciliation decision before treating any unmerged content as canonical.

## 5. Operational limitations

1. **Receipts can be incomplete or misleading if read without their schema.** Inspect nested results, scope, missing fields, and gate outcomes rather than trusting a single top-level boolean.
2. **Tests are environment-bounded.** Optional dependencies, timeouts, platform behavior, and pytest selection affect what a run can establish. Historical counts in repository documents are records, not evidence that a fresh run happened today.
3. **A passing local check is not external validation.** It does not substitute for hosted review, a completed security scan, independent replication, a deployment canary, or observation of a scientific prediction.
4. **Status language can outgrow evidence.** Registry labels, benchmark scores, theorem counts, and “closed” labels must be interpreted using their definitions, assumptions, and current reassessments.
5. **Compatibility and optionality matter.** Legacy routes and optional backends should remain labeled as such; they must not be mistaken for the primary control plane or universally available capability.
6. **Evidence requires stewardship.** Retention, freshness, source integrity, and changed-surface invalidation are part of the design. Reusing an old receipt is not a new verification.

The current truth boundary is especially important: `docs/TRUTH_LAYER.md`’s latest visible Sprint DE entry describes a fixed-background linearized zero-mode result and explicitly says that the framework-level relaxation law and physical-time evolution obligations remain open. `proof/TIER_1_FORMAL.md` likewise explains that its checks verify particular assertions, not every manuscript claim. This whitepaper uses those documents as engineering examples of scoped claims, not as evidence that the underlying physics is established.

## 6. Three gate certifications

These are **paper-level scope certifications** about the design described here, not new runtime tests, product approvals, or scientific certifications.

1. **Gate 1 — Authority and provenance: PASS, scoped.** The paper identifies canonical status surfaces and describes its checked-out-mainline boundary. Remote branch refs have not been comprehensively reconciled; branch provenance does not elevate unmerged work to canonical status.
2. **Gate 2 — Evidence/status separation: PASS, scoped.** The paper distinguishes source-of-truth records, receipts, statuses, tests, and external validation, and cites concrete examples where a well-formed receipt or passing scoped test does not mean promotion or closure.
3. **Gate 3 — External and scientific validation: HOLD.** No scientific confirmation, external review, current full-suite pass, security clearance, or product live-readiness is certified by this paper. Those require their own current, scope-matched evidence and responsible review.

## 7. Reproducibility pointers

No tests or verification commands were run for this whitepaper. The links below are **reproduction pointers**, not claims of a fresh pass:

- From the repository root, `proof/TIER_1_FORMAL.md` lists its bounded checks: `python proof/VERIFY.py`, `python proof/ALGEBRA_PROOF.py`, and `python -m pytest tests/test_metric.py tests/test_evolution.py tests/test_fixed_point.py -q`. Read its “Epistemic Boundary” and “Theorem Labeling Key” before interpreting outcomes.
- The execution-spine behavior is covered in `tests/test_execution_spine.py`; a focused rerun can be selected with `python -m pytest tests/test_execution_spine.py -q`.
- Product 20 gate definitions and required packets are in `12-AZ-IP/20-psicat-navigator/PSICAT_SPC_BENCHMARK_GATES.md` (“Promotion gates” and “Evidence packet requirements”). Existing examples are in `12-AZ-IP/20-psicat-navigator/benchmarks/stage_b/receipts.json` and `stage_c/receipts.json`.
- For repository-wide truth and freshness, start from `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md` (“Canonical truth surfaces,” “Shared execution-spine contract,” and “Sanity rules”), then read `docs/TRUTH_LAYER.md`’s “Foundation reassessment” and the current dated sections.

Reproduction requires recording the command, environment, exact scope, exit status, skips/deselections, and any missing optional or hosted signals. Do not copy a historical count into a new execution report.

## Glossary

- **Canonical source of truth:** The maintained record designated to govern a particular status or claim question.
- **Evidence artifact / receipt:** A retained machine- or human-readable record of inputs, outputs, checks, and provenance for a bounded operation.
- **Execution spine:** A shared contract that makes artifacts, health, governance, and promotion metadata readable across products and lanes.
- **Fail-closed:** Missing or invalid required evidence yields hold/failure rather than an assumed pass.
- **Gate:** A rule-bound decision point with explicit acceptance criteria and failure reasons.
- **Promotion:** A separately governed change in readiness or authority; it is not implied by producing a receipt.
- **Scoped test:** A test run whose assertion set, environment, and omitted areas are stated rather than generalized to the whole system.
- **External validation:** A relevant signal beyond the local code assertion, such as completed independent review, security analysis, deployment observation, or empirical measurement.

## Appendix A — Repository source register

Repository sources consulted for this paper:

1. `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md` — canonical surfaces, contract fields, phases, sanity rules, and completion boundary.
2. `src/infrastructure/execution_spine.py` — schema version, record and health-check structures, governance builder, and repository-relative path handling.
3. `tests/test_execution_spine.py` — serialization, schema, path, and adjacent-artifact contract tests.
4. `12-AZ-IP/20-psicat-navigator/README.md` — Product 20 identity, response contract, local/optional provider boundaries, and navigation pointers.
5. `12-AZ-IP/20-psicat-navigator/PSICAT_EXECUTION_BOARD.md` — execution packet, blockers, validation doctrine, and non-claim.
6. `12-AZ-IP/20-psicat-navigator/PSICAT_EXPLAINER.md` — stated product goals and non-claims.
7. `12-AZ-IP/20-psicat-navigator/PSICAT_SPC_BENCHMARK_GATES.md` — benchmark scoring, hard failures, gates, and evidence packet requirements.
8. `12-AZ-IP/20-psicat-navigator/PSICAT_VALIDATION_RESILIENCE_PACKET.md` — missing-signal and scoped-security evidence boundaries.
9. `12-AZ-IP/20-psicat-navigator/benchmarks/stage_b/receipts.json` and `stage_c/receipts.json` — retained benchmark/gate examples, including failed promotion summaries.
10. `src/core/action_to_evolution_traceability.py` and `src/core/action_to_evolution_derived_flow_certificate.py` — examples of executable evidence with explicit synthetic/restricted perimeters and no automatic closure.
11. `proof/TIER_1_FORMAL.md`, `docs/TRUTH_LAYER.md`, and `STATUS.md` — verification scope and current truth/status boundaries.
12. `9-INFRASTRUCTURE/um_live_status.json` — generated historical status metadata, explicitly pointing back to `STATUS.md` and `docs/TRUTH_LAYER.md` for interpretation.

## Appendix B — Further reading

- Start with the [convergence charter](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md), then its [shared execution-spine contract](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md#shared-execution-spine-contract).
- For Product 20 operating context, read the [execution board](../../../../12-AZ-IP/20-psicat-navigator/PSICAT_EXECUTION_BOARD.md), the [benchmark gates](../../../../12-AZ-IP/20-psicat-navigator/PSICAT_SPC_BENCHMARK_GATES.md), and the [validation resilience packet](../../../../12-AZ-IP/20-psicat-navigator/PSICAT_VALIDATION_RESILIENCE_PACKET.md).
- For scientific scope, read `proof/TIER_1_FORMAL.md`, `docs/TRUTH_LAYER.md` (“Foundation reassessment”), `FALLIBILITY.md`, and `STATUS.md` (“What ‘CLOSED’ Means” and “Open Monitoring Modules”).

## Appendix C — External sources

These are external method, provenance, software-engineering, and research-integrity references. They inform the design vocabulary; none independently tested or validates an AxiomZero or Unitary Manifold claim.

1. **W3C Provenance Working Group.** “PROV-O: The PROV Ontology.” W3C Recommendation, 30 April 2013. [Stable W3C specification](https://www.w3.org/TR/2013/REC-prov-o-20130430/). **Role:** provenance concepts and interoperable representations for entities, activities, and agents. **Does not establish:** that a recorded source is true, complete, physically meaningful, or independently checked.
2. **National Academies of Sciences, Engineering, and Medicine.** *Reproducibility and Replicability in Science.* Washington, DC: The National Academies Press, 2019. [DOI: 10.17226/25303](https://doi.org/10.17226/25303). **Role:** research-integrity background for distinguishing computational reproducibility from independent replication and for treating the scope of each carefully. **Does not establish:** that this repository’s commands were rerun, that its claims replicated, or that its theoretical framework is empirically supported.
3. **Souppaya, Murugiah; Karen Scarfone; and Donna Dodson.** *Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities.* NIST Special Publication 800-218, February 2022. [DOI: 10.6028/NIST.SP.800-218](https://doi.org/10.6028/NIST.SP.800-218). **Role:** authoritative secure-development practice guidance relevant to lifecycle controls and remediation. **Does not establish:** a completed CodeQL scan, a clean security result for this repository, or software/physics correctness.
4. **Tabassi, Elham.** *Artificial Intelligence Risk Management Framework (AI RMF 1.0).* NIST AI 100-1, January 2023. [DOI: 10.6028/NIST.AI.100-1](https://doi.org/10.6028/NIST.AI.100-1). **Role:** risk-governance context for documenting, measuring, and managing AI-system risks. **Does not establish:** PsiCat readiness, compliance certification, performance superiority, or correctness of any UM physics claim.
5. **Wilkinson, Mark D., et al.** “The FAIR Guiding Principles for scientific data management and stewardship.” *Scientific Data* 3, 160018 (2016). [DOI: 10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18). **Role:** peer-reviewed background for making research data more findable, accessible, interoperable, and reusable. **Does not establish:** that data are accurate, that an analysis is sound, or that reuse constitutes independent validation.
6. **Association for Computing Machinery (ACM).** “Artifact Review and Badging” (current policy page; no publication year stated). [Official ACM policy](https://www.acm.org/publications/policies/artifact-review-and-badging-current). **Role:** benchmark/reproducibility context distinguishing artifacts evaluated, artifacts available, and results validated. **Does not establish:** that any artifact or result in this repository has received an ACM badge or independent review.

## Index

- **Branch provenance** — [Canonical truth and branches](#4-canonical-truth-is-not-a-branch-count)
- **Execution spine** — [Design goal](#1-design-goal-one-readable-execution-spine); [Stepwise architecture](#2-stepwise-architecture)
- **External validation** — [Evidence/status distinctions](#3-evidence-and-status-are-different-things); [Gate certifications](#6-three-gate-certifications)
- **Fail-closed gates** — [Stepwise architecture](#2-stepwise-architecture); [Three gate certifications](#6-three-gate-certifications)
- **Receipts and tests** — [Evidence/status distinctions](#3-evidence-and-status-are-different-things); [Reproducibility pointers](#7-reproducibility-pointers)
- **Source of truth** — [Design goal](#1-design-goal-one-readable-execution-spine); [Repository source register](#appendix-a--repository-source-register)

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
