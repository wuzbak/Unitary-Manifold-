---
paper_id: 04-systems-engineering-03
category: systems-engineering
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
original_work_provenance: "Newly synthesized from the pinned AxiomZero IP registry and product documentation; not a Substack rewrite."
---

# AxiomZero IP Portfolio and Evidence Boundaries

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope) · [2. How to read the registry](#2-how-to-read-the-registry)
- [3. Portfolio map](#3-portfolio-map) · [4. Shared architecture](#4-shared-architecture)
- [5. Evidence and product claims](#5-evidence-and-product-claims)
- [6. Claim and evidence register](#6-claim-and-evidence-register)
- [7. What remains unreviewed](#7-what-remains-unreviewed)
- [Appendix A — Source register](#appendix-a--source-register) · [Glossary](#glossary)
- [Further reading](#further-reading) · [Index](#index) · [Editorial gates](#editorial-gates)

## Abstract

The checked-out AxiomZero IP registry describes 46 canonical software
products/surfaces, from operating systems and governance engines to research
tools, local clients, and PsiCat applications. Their range shows an unusually
large engineering portfolio, but a registry is a catalog, not a validation
study. This paper organizes the 46 entries into five reading families and
provides a consistent way to separate implemented behavior, test results,
technology-readiness labels, deployment status, scientific assumptions, and
empirical validation. It does not independently audit all product code or
certify the registry's version, test, TRL, safety, efficacy, or deployment
fields.

## Reader route

Start with the product-family table, then use the exact directory in
[`12-AZ-IP/README.md`](../../../../12-AZ-IP/README.md) to inspect one product.
For each claim, trace from the catalog description to the product README,
implementation, focused tests, execution receipts, and any external data or
deployment evidence. A row in the catalog is an entry point, not the end of
that review.

## 1. Question and scope

**Question:** what does the 46-product portfolio contain, and what evidence is
needed before a product description becomes a claim about operational,
scientific, or social performance?

This paper maps product families and sets evidence boundaries. It does not:

- independently count every source file or rerun every product suite;
- independently confirm every self-reported version, TRL, or test count;
- certify security, reliability, accessibility, privacy, safety, or production
  readiness;
- validate a physical theory because an application uses Unitary Manifold
  quantities or terminology;
- treat a registered IP asset, hash, release, demo, or product route as proof
  of ownership, market use, efficacy, or external acceptance.

The source of the inventory is the pinned repository's
[`12-AZ-IP/README.md`](../../../../12-AZ-IP/README.md), which labels itself the
canonical consolidated product registry. Product-specific claims still
require product-level sources.

## 2. How to read the registry

| Registry field | Appropriate reading | Not licensed by the field alone |
|---|---|---|
| Product name, number, folder | Registry identity and a route to documentation/source | That the product is complete or currently released |
| Version | Repository-reported product version | A reproducible release artifact or compatibility guarantee |
| TRL | A repository-assigned readiness label, where present | Independent evaluation or real-world deployment |
| Test count | A registry summary of test evidence | Current passing result, test quality, scientific truth, or whole-product reliability |
| Port/endpoint/platform | Intended interface or development target | A live public service or accessible customer deployment |
| Description | The product's stated purpose/features | The features' completeness, effectiveness, safety, or user outcomes |
| License/IP/fingerprint | Recorded legal or provenance metadata | Legal opinion, ownership adjudication, functionality, or scientific validity |

Any paper that reports a test result must name the exact command, code
revision, environment, scope, outcome, skips/deselections, and limitations.
The [truth-layer conventions](../../../../docs/TRUTH_LAYER.md) govern scientific
status and open obligations. The registry cannot supersede them.

## 3. Portfolio map

The following grouping is a navigation aid over registry entries 01–46. Names
and descriptions are the registry's own; the family labels below are editorial
organization, not separate product-status claims.

| Family | Product numbers and registered names | Main review questions |
|---|---|---|
| **Core OS, kernels, governance, and scientific systems** | 01 Axiom OS Core Suite; 02 AZ-KERNEL Rust Kernel; 03 EIGE Governance Engine; 04 UM-SOS Scientific OS; 05 UOS Kernel Prototype | Which parts execute locally, in a hosted service, or only in a prototype? What behavior is tested, what authority does each system rely on, and where are user/data boundaries? |
| **Synthesis, domain tools, education, and falsification** | 06 Omega Synthesis Engine; 07 Holon Zero Engine; 08 AxiomZero Journalist AI; 09 OmegaHolon Engine; 10 Filmer's Companion; 11 Terra OS; 12 Lithos OS; 13 Delphi; 14 SDAM; 15 Pentacorder; 16 AxiomZero Ω Oracle; 17 UM Physics Image Generator; 18 UM Reader / Educator; 19 Falsification Observatory | Which outputs are deterministic calculations, model interpretations, external observations, or user-entered values? What independent baselines and validation endpoints exist? |
| **PsiCat and local application surfaces** | 20 PsiCat Navigator; 21 UM Geophysical Monitor; 22 AxiomZero SGE; 23 PsiCat DM Guide & Player Assistant; 24 PsiCat Web Browser; 25 PsiCat Braided Brain; 26 UM-ARTS; 27 PsiCat's Vite Web Workbench | What is a scaffold versus a working local tool? Which actions require approval? What is offline/local, networked, model-driven, or explicitly out of scope? |
| **Applied-science and research tools** | 28 AZ Calorimetry Console; 29 AZ Polariton Vortex Analyzer; 30 AZ Materials Screening Engine; 31 AZ Braided Qubit Ansatz Studio; 32 AZ Phi-Debt Early Warning Library; 33 AZ Accessibility Pipeline; 34 AZ Domain Experts Pack; 35 AZ UOS/AZ-KERNEL Bridge; 36 AZ Differentiable Cosmology Slider; 37 AZ Holographic Condensed-Matter Comparator; 38 AZ Formal Verification Library; 39 AZ Research-Debt Tracker; 40 AZ Live-Data Harness; 41 AZ Media & Feature-Inspection Suite; 42 AZ Awareness & Creation Toolkit; 43 AZ Geometric Tori Transformer; 44 AxiomZero Weave | Are inputs measured, fetched, synthetic, illustrative, or supplied by the user? What is the actual executable perimeter? Does a tool implement a conventional algorithm, a mathematical analogy, or a proposed physical mechanism? |
| **Portfolio clients** | 45 AxiomZero PC Suite; 46 AxiomZero Android Suite For Mobile Phones | Which files and capabilities are bundled? What is local versus networked? Are model downloads explicit? Which target/platform smoke tests exist, and what remains unassessed? |

The catalog describes noteworthy limits in several entries—for example, a
host-side kernel bridge that does not connect to a live kernel; a condensed
matter comparator that does not claim a material correspondence; and desktop
and Android clients that are not marked production-ready. Such qualifications
must remain attached to the product's description when it is summarized.
They are not substitutes for reviewing each product README and current code.

## 4. Shared architecture

The portfolio is not simply 46 independent repositories. The registry points
to shared infrastructure including `12-AZ-IP/lib/az_ip_common/`, shared
product tools, and sub-surfaces of Products 01 and 04. The
[execution-spine convergence charter](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md)
describes intended common evidence/readiness contracts and identifies
convergence targets. Product 20's Navigator is documented as the control plane
for several execution consumers; it should not be replaced by a competing
status ledger or orchestration path.

For review, trace both sides:

1. **Shared contract:** source of identity, schema, readiness, provenance,
   governance, and execution receipt.
2. **Consumer implementation:** product adapter, UI/CLI, runtime, error
   behavior, and tests.
3. **Boundary:** fields or status labels that are descriptive versus those
   proven by a current execution.
4. **Failure behavior:** invalid input, missing optional dependency, timeout,
   denied permission, unavailability, and partial result.

Passing one shared-contract test does not establish that every consumer is
integrated or that the whole portfolio is production-ready.

## 5. Evidence and product claims

Use the following ladder per claim rather than one general badge for a product:

- **Catalog description:** the registry says the product is intended to do X.
- **Source implemented:** a cited code path attempts X under named inputs and
  constraints.
- **Scoped test evidence:** a named command checks assertions about X; only
  the assertions and exact tested version are covered.
- **Execution evidence:** a reproducible receipt demonstrates a run with
  explicit environment, data, and outcome.
- **External operation:** a separately documented deployment or user setting
  demonstrates the service is actually available and operated.
- **Independent validation:** an independent party or accepted benchmark
  assesses the relevant outcome, not merely the software's internal logic.
- **Scientific/real-world validity:** requires a domain-appropriate method,
  measurements, uncertainty, baselines, and falsifiers; it cannot be inferred
  from software status.

These are not universal TRL definitions. They are a paper-level evidence
discipline to prevent product descriptions and test suites from being
overgeneralized.

## 6. Claim and evidence register

| Claim | Evidence | Status | What remains unestablished |
|---|---|---|---|
| The pinned registry contains 46 numbered software products/surfaces. | `12-AZ-IP/README.md` product table | Directly countable repository inventory | Current external availability, release status, functionality, or independent audit |
| Product evidence and scientific evidence are distinct. | Registry's own limits; `STATUS.md`; `docs/TRUTH_LAYER.md`; Tier-1 scope | Explicit repository boundary | Whether every product paper or external summary preserves the boundary |
| Products share infrastructure and convergence targets. | IP README and execution-spine convergence charter | Repository architecture/documentation claim | Complete production integration across every consumer |
| Registered version, TRL, test, and feature fields certify maturity. | No independent evidence sufficient | **Not established** | Requires per-product release, execution, deployment, and validation evidence |
| All 46 products have peer-reviewed whitepapers. | Current collection has selected portfolio/application papers only | **False for this collection** | Product-family studies and individual case studies remain planned |

## 7. What remains unreviewed

This document is a portfolio map, not a full Product 01–46 audit. Remaining
work includes:

- a primary-case paper for each coherent family, followed by product-specific
  papers where the underlying evidence or risks differ;
- verification of each product's current status, version, test command,
  runtime behavior, dependency and data boundary;
- production, security, privacy, accessibility, reliability, installation,
  rollback, and platform-specific review;
- empirical validation for tools that make physical, environmental, medical,
  social, or scientific claims;
- an external-surface comparison with the AxiomZero webspace, Hugging Face
  Spaces, and Zenodo record, keeping each revision distinct.

The [Master Coverage Map](../MASTER_COVERAGE_MAP.md) tracks these as remaining
coverage rather than implying completion. This paper has completed author
self-check only; independent internal editorial, product, and scientific
reviews have not been performed.

## Appendix A — Source register

| Source | Role |
|---|---|
| [`12-AZ-IP/README.md`](../../../../12-AZ-IP/README.md) | Canonical product inventory and product-specific descriptive boundaries |
| [`12-AZ-IP/IP_REGISTRY.json`](../../../../12-AZ-IP/IP_REGISTRY.json) | Machine-readable asset registry; registration is not efficacy evidence |
| [`12-AZ-IP/FINGERPRINT_MANIFEST.md`](../../../../12-AZ-IP/FINGERPRINT_MANIFEST.md) | Recorded fingerprint/provenance process |
| [`9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`](../../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md) | Shared execution/readiness convergence architecture |
| [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md) | Current physics scope, corrections, and open obligations |
| [`STATUS.md`](../../../../STATUS.md) | Current framework status and test-scope limitations |
| [`proof/TIER_1_FORMAL.md`](../../../../proof/TIER_1_FORMAL.md) | Formal evidence perimeter; not a product-wide or science-wide certification |
| Product directories `12-AZ-IP/01-axiom-os/` through `46-axiomzero-android-suite/` | Primary implementation and product-specific documentation; not all audited by this paper |

## Glossary

- **Evidence boundary:** the exact claim supported by a particular source or
  check, excluding stronger conclusions not tested.
- **IP registry:** a structured catalog of assets and metadata; it is not
  automatically an independent legal or technical judgment.
- **Product family:** an editorial grouping for navigation and review
  allocation, not an assurance boundary.
- **TRL:** a technology-readiness label. In this paper it is reported only as
  the repository's label, not as an independently assessed result.
- **Scoped test:** a check whose evidence is limited to its command, code,
  environment, assertions, inputs, and recorded outcome.

## Further reading

- [`MASTER_COVERAGE_MAP.md`](../MASTER_COVERAGE_MAP.md) — cross-domain
  allocation and external-platform boundaries.
- [`04-systems-engineering/01-evidence-carrying-systems-and-execution.md`](01-evidence-carrying-systems-and-execution.md)
  — shared execution and evidence distinctions.
- [`04-systems-engineering/02-execution-spine-artifacts-and-promotion.md`](02-execution-spine-artifacts-and-promotion.md)
  — artifact and promotion flow.
- [`12-AZ-IP/README.md`](../../../../12-AZ-IP/README.md) — complete local product
  catalog and each product directory.

## Index

- **46-product inventory:** [family map](#3-portfolio-map)
- **Deployment readiness:** [registry field limits](#2-how-to-read-the-registry)
- **Execution spine:** [shared architecture](#4-shared-architecture)
- **Scientific validity:** [evidence ladder](#5-evidence-and-product-claims)
- **Unreviewed work:** [remaining product audit](#7-what-remains-unreviewed)
- **TRL and test counts:** [appropriate reading](#2-how-to-read-the-registry)

## Editorial gates

**Gate 1 — Source traceability:** the canonical registry, shared architecture,
status sources, and product directories are identified. The catalog is not
misrepresented as an independent audit.

**Gate 2 — Epistemic boundaries:** product intent, implementation, tests,
execution, deployment, independent evaluation, and scientific validity are
kept distinct.

**Gate 3 — Reader clarity:** all 46 registered products are organized by
family, review questions are actionable, and remaining work is explicit.
These are editorial checks only; external review has not occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
