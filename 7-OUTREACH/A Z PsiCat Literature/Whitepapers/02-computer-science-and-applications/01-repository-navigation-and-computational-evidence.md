---
paper_id: 02-computer-science-and-applications-01
category: computer-science-and-applications
type: original-commissioned-whitepaper
version: 1
title: "Repository Navigation and Computational Evidence"
date: 2027-01-01
metadata: "PsiCat Whitepaper v1 · Series/Season One"
commissioned_tag: "AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai."
original_work_provenance: "Newly synthesized for this commission; not a Substack rewrite."
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
---

# Repository Navigation and Computational Evidence

## A scoped entry paper on software, scientific claims, and PsiCat

**Date:** 2027-01-01  
**Metadata:** *PsiCat Whitepaper v1 · Series/Season One*  
**Commissioned tag:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.  
**Original-work provenance:** Newly synthesized for this commission; not a Substack rewrite.  
**Source revision:** `fbd745261575f539fa43a387a3096fe41cec90d3` (checked-out mainline snapshot)

> **Scope note.** This is a scoped entry paper, not full coverage of Product 20, the Unitary Manifold, its scientific claims, or every repository lane. It describes a method for navigating computational evidence without confusing software behavior with mathematical or empirical confirmation.

## Table of contents

- [Introduction](#introduction)
- [The evidence ladder](#evidence-ladder)
- [Gate-aware navigation method](#navigation-method)
- [Machine-reviewable artifacts](#machine-artifacts)
- [Optional integrations](#optional-integrations)
- [Quantum simulation lane](#quantum-adjacent-lane)
- [Claims and evidence status](#claims-evidence-status)
- [Boundaries and failure modes](#boundaries-failure-modes)
- [Reproducibility pointers](#reproducibility-pointers)
- [Glossary](#glossary)
- Appendices: [reading sequence](#reading-sequence), [source register](#source-register)
- [Further reading](#further-reading)
- [External sources](#external-sources)
- [Editorial gate certifications](#editorial-gates)
- [Index](#index)

<a id="introduction"></a>
## Introduction: a map is not the place

Imagine a large library. A map can help you find a book, and a checklist can tell you whether the book has the expected pages. Neither proves that every sentence in the book is true. Scientific software has the same distinction: a program can run, and its tests can pass, while a scientific idea still needs a mathematical argument or a real-world measurement.

PsiCat is a repository navigator designed to help people find relevant code, documents, tests, and status signals while keeping those differences visible. Its useful promise is not “the computer has proved the theory.” It is closer to: “Here is where this claim is stated, here is the software that implements a related calculation, here are checks that exercise it, and here is what those checks do not establish.”

This paper treats PsiCat as a gate-aware repository product: an interface and set of software surfaces that can organize evidence and preserve boundaries. It does not treat the product name, an API response, a green test, or a registry label as a scientific certificate.

<a id="evidence-ladder"></a>
## 1. The evidence ladder

Computational work is easiest to read when its evidence types are kept separate:

1. **Implementation:** source code performs a specified operation.
2. **Software check:** tests or scripts check selected behaviors, invariants, or numerical relationships.
3. **Mathematical result:** a proposition follows from stated assumptions through an argument whose dependencies and scope are inspectable.
4. **Empirical validation:** measurements or observations, with suitable provenance and uncertainty treatment, support a claim about the world.

These are related, but they are not interchangeable. Tests can catch a coding mistake without proving a theorem. A proof can establish a conditional mathematical statement without showing that a physical system obeys its assumptions. An empirical match can support a model without proving every derivation behind it.

The repository explicitly makes this distinction. `proof/TIER_1_FORMAL.md` defines an isolated formal evaluation surface, names its verification commands, and says that passing assertions verifies those assertions—not every manuscript claim. It points readers to `docs/TRUTH_LAYER.md#foundation-reassessment` for remaining obligations. That reassessment records, among other items, a corrected metric normalization, a fixed-plane photon obstruction, a reciprocal-bound counterexample, and unresolved action-to-evolution obligations. It warns that neither test success nor a “PROVED” label upgrades those findings to empirical confirmation.

<a id="navigation-method"></a>
## 2. A stepwise view of gate-aware navigation

The following is a reading model for PsiCat’s repository method, not a claim that every response is generated by one fixed pipeline or a single model.

### Step 1 — Establish the question’s lane

First ask what kind of answer is wanted: a source location, a software behavior, a test result, a formal proposition, a scientific status, or an external empirical finding. Those categories need different evidence. The Product 20 README describes PsiCat as a repository-specific, gate-aware interface, and `PSICAT_PROGRAM.md` records implemented surfaces and retained epistemic constraints.

### Step 2 — Route to inspectable material

The local graph implementation in `12-AZ-IP/20-psicat-navigator/ox_navigator/engine/merlin_repo_graph.py` discovers eligible source and documentation files, records structural metadata, and supports query-oriented context selection. The gate parser in `ox_navigator/engine/gate_parser.py` extracts explicit gate labels and pillar-like identifiers using lexical patterns. These components can make repository material easier to locate; lexical detection is not semantic proof and graph membership is not endorsement.

### Step 3 — Keep the source chain visible

An answer should point back to the exact repository locations from which it was assembled. Product 20’s response contract describes a structured response with follow-ups, sources, and contextual attribution fields. `merlin_science_evidence.py` goes further for its evidence-evaluation lane: it defines stable SHA-256 digests for JSON-compatible records and requires caller-supplied verification rather than accepting a receipt’s own “verified” flag. A hash can bind bytes or a record to an identifier; it does not certify that the content is true, complete, or scientifically adequate.

### Step 4 — Label the gate, not just the result

The formal labeling key in `proof/TIER_1_FORMAL.md` distinguishes **PROVED**, **DERIVED**, **GEOMETRICALLY MOTIVATED**, **CONDITIONAL THEOREM**, and **CONJECTURE**. These labels carry different burdens. For example, the document states that selecting \(n_w=5\) from \(\{5,7\}\) depends on a candidate set and boundary-phase rule, while identifying SU(5) from a species count is geometrically motivated rather than a uniqueness theorem.

PsiCat’s gate-aware role is to preserve such distinctions in navigation and reporting, not to manufacture a stronger status from the mere presence of a label.

### Step 5 — Treat checks as bounded observations

A software check has a scope: a test file, assertion, configuration, dependency set, branch, and execution environment. Its result should be reported with that scope. Product 20’s validation-resilience packet says that incomplete analysis is a missing signal, not a clean result, and that scoped evidence must not be presented as full-repository evidence. The same discipline applies to ordinary tests.

### Step 6 — Escalate claims that need another kind of evidence

If a question asks whether a physical prediction is true, source navigation alone cannot settle it. If it asks whether an implementation satisfies a formal specification, a source trace plus relevant checks may help, but proof obligations remain distinct. The repository’s canonical truth surfaces and claim records are the route for status context; external observation and mathematical derivation still require their own evidence.

<a id="machine-artifacts"></a>
## 3. What machine-reviewable artifacts can—and cannot—do

Machine-readable artifacts help people compare runs and review scope. The Execution Spine Convergence Charter (`9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`, sections **Canonical truth surfaces**, **Shared execution-spine contract**, and **Sanity rules**) calls for artifact identity and kind, lane, status, summary, canonical sources, governance metadata, health checks, and promotion metadata. It also says no promotion language should appear without receipt-backed benchmark evidence and no optional backend should be presented as guaranteed capability.

Examples of useful artifacts in Product 20 include:

- **Repository graph/context records:** help locate files and connect symbols or documentation. They may become stale or omit a relevant source unless discovery and invalidation are correct.
- **Gate and status fields:** make a result easier to classify and compare. A field named `status` is still a software statement, not an independent proof.
- **Execution manifests and receipts:** record parameters, source identity, backend, and outputs. A receipt is only as trustworthy as its provenance and verification process.
- **Benchmark specifications and reports:** define tasks and scoring. Product 20’s README explicitly says its shipped science-collaboration benchmark is pending a real model run; deterministic recorded-output evaluation checks an engineering contract, not model advantage.
- **Hashes and schema versions:** support integrity and compatibility checks. They do not authenticate a scientific premise merely by existing.

The evidence evaluator in `12-AZ-IP/20-psicat-navigator/ox_navigator/engine/merlin_science_evidence.py` is especially instructive: it separates public example calibration challenges from held-out model evidence, calls for objective scoring and independently verified execution artifacts, and states that fixtures and self-attested receipts do not establish model benefit. The artifact makes review more disciplined; it does not eliminate the need for review.

<a id="optional-integrations"></a>
## 4. Optional integrations and honest capability descriptions

The Product 20 README describes a local-first model route and an optional compatibility fallback. A locally configured inference service is operator-provided; PsiCat does not verify its installed model weights, and model answers remain unverified against cited evidence. The OpenRouter-compatible fallback requires explicit configuration and credentials and is not the default path. When an inference provider is absent or fails, the documented behavior can fall back to deterministic retrieval rather than automatically installing a model.

This is a valuable software design boundary: **optional means optional**. A dependency listed in `requirements.txt`, a protocol interface in source, a health-check field, or a mock adapter does not prove that a production provider is available. The same principle applies to optional scientific packages and hardware integrations. Availability, compatibility, execution, and scientific validity are separate claims.

<a id="quantum-adjacent-lane"></a>
## 5. Quantum simulation as adjacent engineering work

The repository’s quantum lane is explicitly treated as adjacent, non-hardgate work. The Execution Spine Convergence Charter identifies `src/quantum/` as an adjacent execution consumer and requires optional-backend truth to remain explicit. This distinction matters because a simulation can be useful engineering without becoming a hardgate physics result.

For example:

- `src/quantum/kk_vqe.py` describes a **classical simulation** of a VQE-style circuit using NumPy/SciPy. It says no quantum hardware is needed for that implementation; the source’s circuit-to-hardware correspondence is a design intention, not evidence that a device run occurred.
- `src/quantum/xdiag_bridge/contract.py` labels the UM↔XDiag contract an **adjacent engineering lane (non-hardgate)**. Its schema and parity-oriented interchange support reproducible data exchange; they do not alter core physics claims.
- `src/quantum/xdiag_bridge/workflow.py` builds export payloads and ingests results into an artifact shape. The existence of those functions does not establish that an external XDiag installation was used.
- `src/quantum/execution.py` includes a simulator-first path and a mock hardware adapter that returns emulated queue/compile metadata. Mock timing is not hardware measurement.
- `src/quantum/pillar716_xdiag_production_stub.py` uses `STATUS = "SCAFFOLD"` and a mock solver. Its `XDIAG_PRODUCTION_STUB_VALIDATED` identifier must not be confused with validation of a production XDiag deployment or a physical result.

The appropriate claim is modest: the repository contains quantum-simulation and interoperability software, with code and tests that can check defined engineering behaviors. The lane remains non-hardgate; it is not evidence that the core theory has been experimentally confirmed.

<a id="claims-evidence-status"></a>
## 6. Claims, evidence, and present boundaries

| Claim | Evidence location | What the evidence supports | What it does not support |
|---|---|---|---|
| PsiCat is an implemented repository-navigation product. | `12-AZ-IP/20-psicat-navigator/README.md` (**What PsiCat is**, **PsiCat response contract**); `PSICAT_PROGRAM.md` (**Implemented surfaces**) | A repository-local product with documented UI, engine, response, and API surfaces. | That every planned surface is complete, deployed, reliable in every environment, or scientifically authoritative. |
| Repository graph and gate parsing are software mechanisms. | `ox_navigator/engine/merlin_repo_graph.py`; `ox_navigator/engine/gate_parser.py` | Code exists for local structural discovery/context selection and lexical gate extraction. | That retrieval is exhaustive, a label is correct, or a listed source proves a claim. |
| Tier-1 checks have a defined formal/software scope. | `proof/TIER_1_FORMAL.md` (**Formal Scope**, **Verification Commands**, **Epistemic Boundary**) | The stated scripts and tests are intended to check particular assertions and implementation behavior. | Whole-repository proof, complete theory closure, or empirical confirmation. |
| Foundation obligations remain visible. | `docs/TRUTH_LAYER.md#foundation-reassessment` | The record documents corrections, counterexamples, and surviving obligations. | That all historical or current scientific claims have been resolved. |
| A machine-readable artifact improves replay and review. | `merlin_science_evidence.py`; Execution Spine Charter (**Shared execution-spine contract**) | Records can be structured, hashed, attributed, and checked under explicit rules. | Truth, independent source authenticity, or validity of unchecked receipts. |
| Quantum software is an adjacent lane. | `src/quantum/xdiag_bridge/contract.py`; Execution Spine Charter (**Adjacent execution consumers**, **Sanity rules**) | The bridge is marked non-hardgate and the charter keeps adjacent execution explicit. | Core-claim promotion, hardware execution, or experimental confirmation. |
| Empirical validation requires empirical evidence. | `12-AZ-IP/20-psicat-navigator/README.md` (**External science evidence and collaboration evaluation**) | The product documentation distinguishes deterministic contract checks from a real model run and says the shipped benchmark is pending. | A benchmark result or external confirmation not actually recorded and reviewed. |

<a id="boundaries-failure-modes"></a>
## 7. Boundaries and failure modes

### Stale, partial, or mismatched sources

A repository navigator can miss files, route to an outdated record, or show evidence from a different branch or revision. File discovery, source signatures, explicit paths, and revision-bound artifacts reduce these risks but do not make a navigation result automatically complete. Readers should inspect the cited source and ask whether it matches the claim and the relevant revision.

### Test success inflated into scientific status

Tests establish only that the checked conditions passed in the tested environment. A test can encode an assumption, exercise a mock, or miss a failure mode. `proof/TIER_1_FORMAL.md` directly rejects the inference from passing assertions to proof of every manuscript claim. The foundation reassessment likewise cautions that executable bookkeeping is not empirical confirmation.

### Labels and receipts treated as authority

Labels are useful indexing cues, not substitutes for inspecting assumptions and dependencies. A hash detects certain changes; it does not demonstrate source authenticity. A receipt needs an independent verification path. The Product 20 evidence evaluator’s verifier boundary and its rejection of self-attested verification are good examples of fail-closed design.

### Optional service or dependency unavailable

Model providers, scientific libraries, external services, and hardware adapters may be absent, misconfigured, or incompatible. Reports should show unavailable or fallback state rather than silently converting it into a successful external run. A local retrieval response may still be useful, but it is not a model-backed answer.

### Branch coverage mistaken for canonical truth

This paper’s repository-source scope is pinned to checked-out source commit `fbd745261575f539fa43a387a3096fe41cec90d3` (the mainline checkout), not to a mutable branch name alone. The commissioning scope note says the worktree has local `main` and `origin/main`, while remote discovery exposes 1,163 branch refs and an open-PR query returned no rows. Remote branches have not been comprehensively ingested or reconciled here. Those facts do not establish that parallel work is absent. No unmerged branch work is treated as canonical, and this paper does not cherry-pick or infer branch status from local names.

### Scope mistaken for closure

This paper covers selected Product 20, formal-scope, truth-layer, execution-spine, and quantum materials. It does not audit all code, all claims, every branch, deployments, external credentials, or all empirical literature. Its narrow focus is intentional: it is a scoped entry paper, not full coverage.

<a id="reproducibility-pointers"></a>
## 8. Reproducibility pointers

The following are repository pointers for a future reader to inspect or run; **no commands are claimed to have been run for this whitepaper**.

From the repository root, `proof/TIER_1_FORMAL.md` lists these checks for its isolated surface:

```bash
python proof/VERIFY.py
python proof/ALGEBRA_PROOF.py
python -m pytest tests/test_metric.py tests/test_evolution.py tests/test_fixed_point.py -q
```

For Product 20, inspect `12-AZ-IP/20-psicat-navigator/tests/` and its `conftest.py`; a focused test invocation can be formed for the relevant test file(s), while noting that a focused result is not full-suite evidence. For quantum-adjacent behavior, inspect the tests corresponding to `src/quantum/` and `src/quantum/xdiag_bridge/`, and check whether a test uses a simulator, mock, fixture, or real external backend. Before interpreting a run, record the command, revision, environment, dependencies, selected tests, skips, failures, and whether the backend actually executed.

For scientific status, use `docs/TRUTH_LAYER.md#foundation-reassessment` together with `FALLIBILITY.md` and the relevant claim record. For shared status/artifact fields and promotion rules, use `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`. A reproducible software run is a bounded software observation; it does not, by itself, close a proof obligation or supply empirical data.

<a id="glossary"></a>
## Glossary

- **Adjacent lane:** Work tracked alongside the core claim set but not promoted as a hardgate physics claim.
- **Artifact:** A structured record of inputs, execution context, outputs, and provenance intended for inspection or replay.
- **Empirical validation:** Assessment against observations or measurements from the relevant physical or real-world system.
- **Formal proof:** A derivation of a proposition from explicit assumptions, with proof dependencies and scope examined.
- **Gate-aware navigation:** Organizing answers around explicit claim categories, evidence sources, boundaries, and unresolved status.
- **Hardgate:** A repository’s designated core claim/evidence path; a label does not itself guarantee scientific closure.
- **Mainline:** The checked-out canonical branch context used for this paper; it is not a census of all remote branch work.
- **Mock:** A substitute component that imitates an interface or produces controlled output without performing the real external operation.
- **Receipt:** A machine-readable record of an execution or review. Its meaning depends on provenance and verification.
- **Scoped test evidence:** Results from a named subset, configuration, and execution context; not an all-repository result.

<a id="reading-sequence"></a>
## Appendix A — Reading sequence

1. Start with `12-AZ-IP/20-psicat-navigator/README.md`, especially **What PsiCat is**, **PsiCat response contract**, and **External science evidence and collaboration evaluation**.
2. Read `12-AZ-IP/20-psicat-navigator/PSICAT_PROGRAM.md`, especially **Implemented surfaces** and **Governance and epistemic constraints retained**.
3. Read `proof/TIER_1_FORMAL.md`, then follow its link to `docs/TRUTH_LAYER.md#foundation-reassessment`.
4. Read `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`, especially **Canonical truth surfaces**, **Shared execution-spine contract**, and **Sanity rules**.
5. Inspect the implementation files named in Sections 2–5, and read their corresponding tests before interpreting results.

<a id="source-register"></a>
## Appendix B — Source register

| Repository path | Role in this paper |
|---|---|
| `12-AZ-IP/20-psicat-navigator/README.md` | Product identity, response contract, provider configuration, evidence-evaluation boundaries |
| `12-AZ-IP/20-psicat-navigator/PSICAT_PROGRAM.md` | Implemented-surface inventory and retained governance constraints |
| `12-AZ-IP/20-psicat-navigator/ox_navigator/engine/merlin_repo_graph.py` | Local graph discovery and context-routing implementation |
| `12-AZ-IP/20-psicat-navigator/ox_navigator/engine/gate_parser.py` | Lexical gate/pillar extraction and response classification |
| `12-AZ-IP/20-psicat-navigator/ox_navigator/engine/merlin_science_evidence.py` | Stable evidence digests, verifier boundary, benchmark scope language |
| `12-AZ-IP/20-psicat-navigator/PSICAT_VALIDATION_RESILIENCE_PACKET.md` | Scoped-versus-full validation doctrine and incomplete-signal language |
| `proof/TIER_1_FORMAL.md` | Formal entry surface, commands, labels, and explicit boundaries |
| `docs/TRUTH_LAYER.md#foundation-reassessment` | Corrections, counterexamples, unresolved foundation obligations |
| `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md` | Canonical status/artifact contract, optional-backend and promotion rules |
| `src/quantum/kk_vqe.py` | Classical VQE-style KK simulation description |
| `src/quantum/xdiag_bridge/contract.py` | Non-hardgate adjacent interoperability contract |
| `src/quantum/xdiag_bridge/workflow.py` | Export/ingest artifact workflow |
| `src/quantum/execution.py` | Simulator-first execution and mock-adapter boundary |
| `src/quantum/pillar716_xdiag_production_stub.py` | Explicit scaffold/mock example |

<a id="further-reading"></a>
## Further reading — repository

- `FALLIBILITY.md` — documented limitations and open problems.
- `docs/CLAIM_MASTER_BOARD.md` — claim-level tracking and status context.
- `12-AZ-IP/20-psicat-navigator/PSICAT_VALIDATION_RESILIENCE_PACKET.md` — what to say when validation is incomplete.
- `src/quantum/` and `src/quantum/xdiag_bridge/` — adjacent simulation and interoperability implementation.
- `4-IMPLICATIONS/brain/MALECNS_CONNECTOME_BRIDGE.md` — a separately scoped example of computational reproduction and its evidentiary limits.

<a id="external-sources"></a>
## External sources — methods and context

These sources inform general practice and terminology. None directly tests an AxiomZero or Unitary Manifold claim; none is cited as independent validation of one.

1. **National Academies of Sciences, Engineering, and Medicine (2019), _Reproducibility and Replicability in Science_.** National Academies Press. [https://doi.org/10.17226/25303](https://doi.org/10.17226/25303). **Role:** authoritative background for distinguishing reproducibility, replicability, transparency, and scientific evidence. **Does not establish:** that any repository result is reproducible, replicated, or physically correct.
2. **Wilson, G., et al. (2014), “Best Practices for Scientific Computing.”** _PLOS Biology_ 12(1): e1001745. [https://doi.org/10.1371/journal.pbio.1001745](https://doi.org/10.1371/journal.pbio.1001745). **Role:** peer-reviewed scientific-software practice background, including practices aimed at improving software reliability and researcher productivity. **Does not establish:** that this repository follows every recommendation or that its scientific claims are valid.
3. **Sandve, G. K., Nekrutenko, A., Taylor, J., and Hovig, E. (2013), “Ten Simple Rules for Reproducible Computational Research.”** _PLOS Computational Biology_ 9(10): e1003285. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285). **Role:** practical background for preserving workflows, software versions, and computational provenance. **Does not establish:** reproducibility of any cited repository computation or empirical support for its conclusions.
4. **Association for Computing Machinery (ACM), “Artifact Review and Badging — Current.”** [Official policy](https://www.acm.org/publications/policies/artifact-review-and-badging-current). **Role:** authoritative process guidance that separates artifact evaluation/availability from results validation and distinguishes badges. **Does not establish:** that this repository has undergone ACM review, earned a badge, or independently validated a result.
5. **Peruzzo, A., et al. (2014), “A variational eigenvalue solver on a photonic quantum processor.”** _Nature Communications_ 5, 4213. [https://doi.org/10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213). **Role:** peer-reviewed primary-method background for a VQE demonstration involving a photonic processor and classical optimization. **Does not establish:** that `src/quantum/kk_vqe.py` ran on quantum hardware, that its KK Hamiltonian is physically validated, or that any Unitary Manifold claim is confirmed.

The external references above are a separate class from the **Appendix B — Source register**, which lists repository material used directly in this paper. They provide general methods or background only, not endorsement, testing, or validation of AxiomZero or Unitary Manifold claims. Publisher/issuing-organization search records were used to check the bibliographic details and DOI or official policy URL; each item is included only for the stated contextual role.

<a id="editorial-gates"></a>
## Editorial gate certifications

These are editorial certifications about this paper’s construction, not independent technical audits, product approvals, or scientific certifications.

1. **Source-traceability gate — PASS.** Material claims are paired with exact repository paths and, where useful, section anchors; the source register identifies the principal documents and modules used.
2. **Epistemic-separation gate — PASS.** The paper distinguishes implementation, software checks, mathematical proof, and empirical validation, and does not promote the quantum lane to hardgate status.
3. **Scope-and-provenance gate — PASS.** The text identifies itself as a scoped entry paper, states its mainline and remote-branch limitations, does not claim commands ran, and records the requested original-work provenance.

<a id="index"></a>
## Index

- **Artifacts and receipts:** [machine-reviewable records](#machine-artifacts)
- **Empirical validation:** [evidence ladder](#evidence-ladder); [boundaries](#boundaries-failure-modes)
- **Formal proof:** [evidence ladder](#evidence-ladder); [Tier-1 scope](#claims-evidence-status)
- **Gate-aware navigation:** [method](#navigation-method)
- **Optional backends:** [integration boundaries](#optional-integrations)
- **Quantum simulation:** [adjacent engineering lane](#quantum-adjacent-lane)
- **Reproducibility:** [pointers](#reproducibility-pointers); [source register](#source-register)
- **Tests and status:** [claims/evidence table](#claims-evidence-status); [failure modes](#boundaries-failure-modes)

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
