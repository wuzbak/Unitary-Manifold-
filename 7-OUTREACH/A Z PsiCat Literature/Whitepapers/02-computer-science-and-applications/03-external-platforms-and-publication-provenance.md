---
paper_id: 02-computer-science-and-applications-03
category: computer-science-and-applications
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
original_work_provenance: "Newly synthesized for this commission from repository metadata and dated external surfaces; not a Substack rewrite."
---

# External Platforms and Publication Provenance

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope) · [2. Evidence classes](#2-evidence-classes)
- [3. Repository and public webspace](#3-repository-and-public-webspace)
- [4. Hugging Face surfaces](#4-hugging-face-surfaces)
- [5. Repository deployment bundles](#5-repository-deployment-bundles)
- [6. Zenodo and citation metadata](#6-zenodo-and-citation-metadata)
- [7. Cross-platform reconciliation](#7-cross-platform-reconciliation)
- [8. Claim and evidence register](#8-claim-and-evidence-register)
- [9. Limitations and next verification](#9-limitations-and-next-verification)
- [Appendix A — Source register](#appendix-a--source-register) · [Glossary](#glossary)
- [Further reading](#further-reading) · [Index](#index) · [Editorial gates](#editorial-gates)

## Abstract

AxiomZero work appears in a canonical repository, a public AxiomZero webspace,
Hugging Face pages, and a Zenodo citation/deposit trail. These surfaces can
share identity while differing in revision, completeness, or verification
status. This paper records what was accessible during a 2027-01-01 review and
sets a safe reconciliation method. The AxiomZero webspace published machine
indexes with a dated build revision and explicit limits; the repository's
local Zenodo metadata names an older release snapshot; indexed Hugging Face
results surfaced two Spaces, but direct account-wide inspection was
unavailable. The evidence supports a provenance map, not a claim that every
external artifact is current, synchronized, or scientifically validated.

## Reader route

Read this as a map of publication surfaces, not as a physics paper. A page
describing a tool is not the same thing as source code, a passing test, a
reproducible run, a measurement, or an external review. Each source here is
tagged with what it can establish and what it cannot.

## 1. Question and scope

**Question:** how should a reader trace AxiomZero material across
`wuzbak/Unitary-Manifold-`, `axiomzerospc.org`, Hugging Face, and Zenodo without
silently combining different revisions or upgrading a description into proof?

This paper records:

- the repository commit used by this whitepaper set;
- a dated snapshot identifier and disclosed inventory from the public
  webspace's machine-facing index;
- the Hugging Face pages surfaced by search, with the direct-fetch limitation;
- the Zenodo DOI and metadata stated by the checked-out repository, and the
  fact that the live Zenodo record was not verified here.

It does **not** certify account ownership, current publication completeness,
release synchronization, reproducibility of remote software, scientific
correctness, operational readiness, or external endorsement.

## 2. Evidence classes

| Class | Example in this paper | What it establishes |
|---|---|---|
| Repository record | `CITATION.cff`, `12-AZ-IP/README.md` | What the pinned repository records about products or publication metadata |
| Dated external artifact | Webspace machine-index hash sidecar | Which artifact revision and build the public site says it generated |
| Search-indexed description | Hugging Face profile/Space search results | That a search service surfaced a description and URL; not full page contents or current runtime behavior |
| External identity/landing page | Zenodo DOI | A target to verify; without a successful current fetch, not the current deposit metadata |
| Interpretation | Cross-platform consistency and risk assessment | A bounded editorial analysis, not a platform audit or proof |

These classes are intentionally not interchangeable. In particular, a
machine-index hash can identify bytes, but does not prove that the indexed
claims are true. A repository citation can identify a DOI, but does not prove
the current deposit matches the repository.

## 3. Repository and public webspace

The source snapshot used as the base for this paper set is commit
`fbd745261575f539fa43a387a3096fe41cec90d3`; the whitepaper files and the
metadata refresh described below are additions or edits in the working tree,
not contents of that pinned commit. They remain uncommitted in this snapshot.
The repository has an explicit
status rule: framework numbers and current scope should be read from its
canonical status/truth sources, not inferred from web marketing or archived
metadata. See [`STATUS.md`](../../../../STATUS.md) and
[`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md).
The public webspace guide additionally names
[`um_live_status.json`](../../../../9-INFRASTRUCTURE/um_live_status.json) as its
authority for framework numbers; it is a separate machine-readable status
surface and does not replace the repository's truth-layer qualifications.

On 2027-01-01, the public webspace supplied its plain-text
[`agent guide`](https://axiomzerospc.org/agent-guide.txt), machine index, and
[`machine-hashes.json`](https://axiomzerospc.org/machine-hashes.json). The hash
sidecar identifies an index build generated 2026-12-28 from webspace commit
`97dafbb338600984f9c92e927abf31f6c0180244`, with tree hash
`6954efb7893916da6a4f267b2bc7004a20e5a1802d9fd47d8f1bcf51e013748f`. Its
machine index describes 4,919 included files and lists routes, functions,
entities, workflows, agents, and dependency inventory counts. These numbers
are **the site's own generated inventory**, not independently counted
repository artifacts or verified software capabilities.

The agent guide is unusually explicit about boundaries: it says the
repository is authoritative for framework numbers, the webspace source is not
fully accurate, machine indexes are not corpus text, and a knowledge exchange
submission stays pending until steward review. It also distinguishes a
deterministic local calculation from a model output and from a placeholder.
These are useful disclosure statements; this paper does not independently
audit every route, workflow, source file, or site assertion.

## 4. Hugging Face surfaces

Search-indexed results returned the
[`Wuzbak` profile](https://huggingface.co/Wuzbak), a
[`Tori Transformer` Space](https://huggingface.co/spaces/Wuzbak/tori-transformer),
and an [`AxiomZero Public Twin` Space](https://huggingface.co/spaces/Wuzbak/axiomzero-webspace).
The indexed results recorded in the coverage map were dated 2026-12-24; this
paper consulted them on 2027-01-01.
The result descriptions characterize the former as a browser-run transformer
and operator suite, and the latter as a public twin with a local deterministic
lane and a model lane not configured in the indexed snapshot.

**Verification boundary:** direct page retrieval failed in this environment,
and search results do not enumerate the account completely. The descriptions
are therefore discovery leads, not verified claims about current source,
build, inference behavior, test results, datasets, or model availability.
No model repositories appeared in the indexed profile result; that does not
prove that none exist. A proper audit should record each Space's current
repository revision, files, runtime status, data flow, model configuration,
and any divergence from the canonical repository.

## 5. Repository deployment bundles

The pinned repository also contains `hf-spaces/README.md`, whose heading says
“Live Spaces (15)” while its table marks only `psicat-navigator` as **LIVE**
and the other fourteen entries as **CODE READY**. Those labels conflict; this
paper does not resolve whether the heading or the status column is intended
to define the live count.
The linked navigator uses the `Wuzbak` namespace. Several individual
deployment READMEs instead link to an `axiomzero` namespace and enumerate a
portal, oracle, CMB calculator, app/tool collections, a VQE sandbox, OS, IP
catalog, and knowledge dataset. For example, see
[`hf-spaces/az-portal/README.md`](../../../../hf-spaces/az-portal/README.md) and
the individual deployment README files linked from the local inventory.

These are repository-authored deployment descriptions, not an external
inventory of what is currently online. The namespace differences are a
provenance and reconciliation question: do not merge the Wuzbak profile,
`axiomzero` links, local deployment bundles, and search results into a single
assumed account or deployment state. Verify every exact public URL and commit
separately. A “CODE READY” label means neither deployed nor tested in the
current hosted environment.

## 6. Zenodo and citation metadata

At the pinned source revision, [`CITATION.cff`](../../../../CITATION.cff)
identified `10.5281/zenodo.19584531` and described a v34.0 release dated
2026-09-02; the two local `.zenodo.json` files carried v35.7 metadata. This
working-tree candidate refreshes local citation metadata to v38.9 and
documents the current evidence boundary; those local edits are not part of
the pinned commit and do not update a public record. The
repository's [`Zenodo submission guide`](../../../../6-MONOGRAPH/zenodo/SUBMISSION_GUIDE.md)
calls the DOI a concept DOI and requires an actual new-version deposit.

The live DOI/Zenodo landing page could not be independently retrieved or
confirmed during this pass. Consequently, the current deposited version,
files, access state, and description are **unverified**. The prior local
citation abstracts contained historical counts and narrative claims that were
not current framework status. The DOI is a citation target, not a current-status
authority. Before using Zenodo as evidence for a claim, check the landing
record, version-specific DOI, deposited files, metadata date, and consistency
with current truth-layer corrections.

## 7. Cross-platform reconciliation

Use the following record for every external artifact cited in a future paper:

1. **Canonical identity:** stable title, author/steward attribution, artifact
   type, and canonical URL.
2. **Exact version:** repository commit/tag or platform revision; for a web
   index, record the sidecar hash and generation timestamp.
3. **Content boundary:** source files, binary/model files, datasets, and
   features actually included. Distinguish link/index presence from file
   contents.
4. **Evidence type:** repository description, source, executable test, run
   receipt, measured dataset, external publication, or editorial synthesis.
5. **Status and divergence:** current, historical, pending, inaccessible, or
   divergent; record which surface is authoritative for which fact.
6. **Independent checks:** state what was re-run or externally confirmed,
   including failures and unavailability.

When two platforms disagree, preserve both values with their revisions and
investigate the mismatch. Do not silently select the more favorable wording.
Do not treat matching text or hashes as scientific confirmation; they establish
content identity only within the stated hash and provenance assumptions.

## 8. Claim and evidence register

| Claim | Evidence | Status | Does not establish |
|---|---|---|---|
| The public webspace published a machine index tied to a dated build and hash sidecar. | Retrieved `machine-hashes.json`; webspace guide/index | Directly observed in the retrieved public artifacts | Accuracy of all indexed content or equivalence to current repository state |
| The webspace says framework numbers belong to repository status sources. | Retrieved `agent-guide.txt` and `llms.txt` | Directly observed as the site's declared policy | That the site or repository always follows the policy |
| Hugging Face search surfaced two named Spaces. | Search results indexed 2026-12-24; consulted 2027-01-01 | Search-index evidence only | Completeness, current state, content, or behavior of the account/Spaces |
| The pinned repository identifies Zenodo DOI `10.5281/zenodo.19584531`; the working tree contains a v38.9 local metadata candidate. | Pinned `CITATION.cff`; working-tree metadata; submission guide | Directly observed at each stated revision boundary | Current Zenodo record contents, version, or status |
| The four surfaces are fully synchronized. | No sufficient evidence gathered | **Not established** | Nothing; this is a required future audit, not a conclusion |

## 9. Limitations and next verification

- This was a targeted, dated surface check, not a complete external account or
  release audit.
- Website machine index and guide are self-descriptions. Their build and hashes
  identify the retrieved artifact but do not validate all underlying claims.
- Hugging Face pages were not directly fetched; result snippets may be stale.
- Zenodo live metadata and files were not checked. Repository metadata is
  historical and must not be presented as current record truth.
- No remote model, app, or API was executed. No performance, security,
  scientific, clinical, or deployment assessment was performed.

**Required next evidence:** direct, version-pinned reads of every public
Hugging Face Space/repository; a current Zenodo API/landing metadata and file
manifest; and a three-way reconciliation against the canonical repository
source. Preserve a dated audit record and state unavailable surfaces rather
than inferring absence.

## Appendix A — Source register

### Repository records

| Source | Role |
|---|---|
| [`STATUS.md`](../../../../STATUS.md) | Current repository scope and status convention |
| [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md) | Canonical corrections, open obligations, and evidence boundaries |
| [`9-INFRASTRUCTURE/um_live_status.json`](../../../../9-INFRASTRUCTURE/um_live_status.json) | Machine-readable framework-number source also named by the webspace guide; not a substitute for truth-layer qualifications |
| [`CITATION.cff`](../../../../CITATION.cff) | Local DOI and release metadata; dated snapshot, not current remote Zenodo proof |
| [`6-MONOGRAPH/zenodo/SUBMISSION_GUIDE.md`](../../../../6-MONOGRAPH/zenodo/SUBMISSION_GUIDE.md) | Repository procedure for updating the Zenodo concept record |
| [`12-AZ-IP/README.md`](../../../../12-AZ-IP/README.md) | Local 46-product portfolio inventory; not independent readiness evidence |
| [`hf-spaces/README.md`](../../../../hf-spaces/README.md) | Repository's 15-entry inventory; its “Live Spaces (15)” heading conflicts with the table's one LIVE / fourteen CODE READY statuses |
| [`hf-spaces/az-portal/README.md`](../../../../hf-spaces/az-portal/README.md) | Example local bundle's separate `axiomzero` namespace links |

### External surfaces

| Source | Retrieved/observed role | Limit |
|---|---|---|
| [AxiomZero webspace](https://axiomzerospc.org/) | Public entry point | A rendered home page is not a full application audit |
| [Agent guide](https://axiomzerospc.org/agent-guide.txt) | Machine-readable retrieval and epistemic rules | Self-authored disclosure |
| [Machine hashes](https://axiomzerospc.org/machine-hashes.json) | Dated build and artifact hashes | Content identity, not claim truth |
| [Hugging Face Wuzbak profile](https://huggingface.co/Wuzbak) | Account discovery | Direct fetch unavailable; search listing may be incomplete |
| [Tori Transformer Space](https://huggingface.co/spaces/Wuzbak/tori-transformer) | Space discovery | Search-index description only in this pass |
| [AxiomZero Public Twin Space](https://huggingface.co/spaces/Wuzbak/axiomzero-webspace) | Space discovery | Search-index description only in this pass |
| [Zenodo concept DOI](https://doi.org/10.5281/zenodo.19584531) | Persistent citation target | Current landing data not verified in this pass |

## Glossary

- **Canonical source:** the source designated to govern a particular fact; it
  can differ by question (for example, repository status versus a product's
  deployment documentation).
- **Concept DOI:** a persistent DOI that identifies a Zenodo work across
  versions; a specific version may have its own record/identifier.
- **Machine index:** generated metadata that locates or summarizes artifacts;
  it is not automatically the full artifact content or proof of its claims.
- **Mirror:** a separately hosted representation that may share content with a
  source but can differ in revision, configuration, or completeness.
- **Provenance:** a record of source, author/steward, revision, transformations,
  and checks sufficient to retrace a claim's path.

## Further reading

- [`MASTER_COVERAGE_MAP.md`](../MASTER_COVERAGE_MAP.md) — cross-repository,
  portfolio, and external-platform work allocation.
- [`WHITEPAPER_TEMPLATE.md`](../WHITEPAPER_TEMPLATE.md) — standard paper
  structure and editorial gates.
- [AxiomZero machine-facing guide](https://axiomzerospc.org/agent-guide.txt)
  — site retrieval rules and its own stated boundaries.

## Index

- **AxiomZero webspace:** [dated index](#3-repository-and-public-webspace)
- **Hugging Face:** [discovery and limitations](#4-hugging-face-surfaces)
- **Zenodo:** [DOI and unverified current record](#6-zenodo-and-citation-metadata)
- **HF deployment bundles:** [local versus external listings](#5-repository-deployment-bundles)
- **Hashes:** [machine index revision](#3-repository-and-public-webspace)
- **Provenance:** [reconciliation method](#7-cross-platform-reconciliation)
- **Status authority:** [repository and site distinction](#3-repository-and-public-webspace)

## Editorial gates

**Gate 1 — Source traceability:** repository commit, local metadata, retrieved
webspace artifacts, and indexed Hugging Face pages are named separately.

**Gate 2 — Epistemic boundaries:** the paper separates source descriptions,
hash identity, software behavior, external record state, and scientific
validation. Unavailable Zenodo/Hugging Face content remains unverified.

**Gate 3 — Reader clarity:** the paper gives a direct retrieval path, a
reconciliation checklist, a claim register, and an actionable list of missing
checks. These are editorial checks only; external review has not occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
