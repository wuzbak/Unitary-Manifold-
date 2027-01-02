# AxiomZero Cross-Surface Source Contract

**Version:** 1.0
**Standing:** Repository integration contract; not a scientific proof, a live
deployment receipt, or a claim that the separate applications are behaviorally
identical.

## Authority and implementation boundary

The Unitary Manifold monorepo is the canonical source for repository-owned
code, scientific claim standing, governance boundaries, product records and
shared interface contracts. Base44 and Hugging Face are linked consumers and
application surfaces. They may keep separate code, infrastructure, models,
databases and authentication. Their implementation differences are not defects
by themselves; they must be named and tested against the relevant shared
contract rather than hidden behind matching labels.

The canonical records remain claim-specific:

| Concern | Repository authority |
|---|---|
| Scientific standing and open obligations | `docs/TRUTH_LAYER.md`, `FALLIBILITY.md`, `docs/CLAIM_MASTER_BOARD.md`, and `9-INFRASTRUCTURE/provenance/canonical_claim_ledger.json` |
| Reported repository status | `9-INFRASTRUCTURE/generate_live_status.py` and its generated `9-INFRASTRUCTURE/um_live_status.json` |
| Product inventory | `12-AZ-IP/IP_REGISTRY.json`; its entries are registry records, not a live deployment count |
| Shared execution/readiness records | `src/infrastructure/execution_spine.py` and `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md` |
| Primary local assistant control plane | Product 20 `/api/psicat`; legacy routes remain compatibility surfaces |

No secondary application may silently replace these records with a hardcoded
status, product count or scientific verdict. A cached copy may be used only
when it is labelled with its source revision and age; otherwise report the
source as unavailable.

## Consumer requirements

1. **Pin related reads to one source revision.** Fetch a repository revision
   first and bind every artifact in a displayed snapshot to that immutable
   commit. Preserve the revision and link in the output.
2. **Preserve the source scope.** Status counters are repository records, not
   evidence that tests were freshly run, a theorem count is a physical proof,
   a registry label is closure, or an external prediction is confirmed.
3. **Keep backend authority local.** Base44 may implement its own persistence,
   authentication and runtime. Repository ownership of shared contracts does
   not grant the monorepo or an agent credentials or permission to write to
   Base44.
4. **Treat Hugging Face as a functional consumer, not a deployment oracle.**
   A Space may read repository status and product records at a pinned commit.
   This does not establish the Space's deployed revision, model availability,
   account ownership or runtime health. The current PsiCat Space chat does not
   receive repository documents automatically.
5. **Test behavior per implementation.** Use shared fixtures where semantics
   are intended to match, preserve independent tests where they are not, and
   record implementation/version/revision with every comparison. Source
   similarity, prompt text and agreement do not establish runtime parity.
6. **Keep effects steward-gated.** Deployment, publishing, permission changes,
   spending and other externally visible effects are not authorized by this
   read-only contract. Do not silently change the live Pentad/braid verdict
   rules or seat a human strand in a reducer.

## Conformance receipt

A parity or integration claim requires all of the following, scoped to the
specific behavior:

- source revision and hashes for each implementation under comparison;
- the contract version and input/output fixtures used;
- exact test command, environment, result and any skipped or unavailable check;
- deployed revision or an explicit statement that deployment was not verified;
- unresolved differences and the observation that would close each one.

A source export hash proves byte identity with that export, not the authenticity
of its origin or that it produced the deployed bundle. A passing local test
proves only the behavior exercised by that test in that implementation.

## Current implementation

`hf-spaces/space_core/repository_source.py` implements
`axiomzero.repository-source/v1`: it fetches the GitHub `main` revision, then
reads live status and the product registry at that pinned commit. The
PsiCat Navigator and AxiomZero Portal use it for their status and portfolio
views. The reader is read-only, validates the response and registry paths,
rejects ambiguous JSON, limits response size and reports unavailable data
without a stale fallback.

The public Base44 source export previously inspected is dated and internally
consistent, but current authenticated source and deployed-bundle parity remain
unverified. Base44 integration must advance from this repository through the
shared records and explicit conformance receipts; this document does not claim
that external work has already been merged or deployed.

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*

*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
