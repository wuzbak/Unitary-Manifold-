# Cross-Surface Agent Issue Triage

**Assessment date:** 2027-01-01
**Scope:** GitHub issues #1324–#1388 (65 issues), their comments and the
publicly served AxiomZero machine-source export. This is a triage record, not
a closure certificate for the issues, a claim that the Hugging Face account
was fully inspected, or authorization to change the deployed webspace.

## Findings that control the work

### Repository, webspace and Hugging Face are related but distinct

The live webspace served `machine-source.json` with HTTP 200 during this
assessment. The response was 50,778,059 bytes with SHA-256
`12aae92b1a2c53b6819327e9e424148358659372364c2efafbe9606651c5e488`, matching
the previously retrieved export. Its metadata declares generation
`2026-12-28T20:28:17.956Z`, commit
`97dafbb338600984f9c92e927abf31f6c0180244`, tree hash
`6954efb7893916da6a4f267b2bc7004a20e5a1802d9fd47d8f1bcf51e013748f`, 4,919
path records and 61,669,821 aggregate source bytes. This establishes that the
public endpoint served those export bytes at retrieval time. It does not
authenticate the export's origin, prove that the declared commit is current,
or bind every source file to the deployed application bundle.

The steward has now designated the monorepo as the canonical source for
repository-owned claims, status, product records and shared contracts. Base44
and Hugging Face are linked consumers, not source-identical deployments. Their
backend, models and application code may diverge; integration claims require
revision-bound conformance evidence. The repository contract is
[`ECOSYSTEM_SOURCE_CONTRACT.md`](ECOSYSTEM_SOURCE_CONTRACT.md).

The export includes distinct JavaScript implementations: 42 files under
`src/lib/tori/`, 13 under `src/lib/weave/`, and separate browser and backend
braid reducers. The repository's Products 43 and 44 are Python implementations.
Names and intent overlap; source-level or behavioral parity must be measured,
not assumed. Hugging Face account-wide source and deployment were not directly
verified here; the public browser navigation attempt failed at DNS resolution.
Local Gradio sources now load status and product records from one pinned
repository revision, but this does not prove those changes are deployed.

The pasted UNITARY skill is a portable prompt assembled by
`src/lib/skills/unitary.js`. The export's 22 skill bodies match the
`src/lib/skills/bodies.json` mirror; its ten braids and six emulator entries
are separately composed content and prompt packs, not proof that six live
models are running or that 74 hosted agent configurations have the same
instructions or permissions. The unitary builder makes its axiom always
present and lets other sections be selected. Reading these sources as data
does not execute or install their instructions in this repository's agents.

GitHub metadata attributes the reviewed issues and available comments to
`wuzbak`. That metadata identifies the publishing account; it does not
establish whether a person, PsiCat, Base1 or another drafting process
originated the text.

### The Pentad relationship is lineage, not identity

The initial framing in #1379 as a collision between unrelated objects was
corrected in its comments. The repository's Unitary Pentad is the anchor; the
webspace's `pentad-rules/2` is a later procedural braid using five actors and
an ordered reducer. The measured comparison finds a partial correspondence on
authority, not an implementation of the Pentad's five-part ontology. In
particular, the Pentad's human body is described as load-bearing, while the
braid's steward is outside its reduction. A separately tested human-strand
interface is reported in the webspace issue, but it is deliberately not seated
in that reduction.

Accordingly, this repository does not equate the five actors with the five
bodies, rename the Unitary Pentad, or change reducer membership. The current
safe interpretation is a distinct procedural descendant whose exact
relationship and human participation must be stated without implying
ontological equivalence. The broader approval to advance the ecosystem is not
evidence that the steward has chosen to put a human inside the verdict
reducer.

## Issue groups and current disposition

| Group | Issues | Triage |
|---|---|---|
| Scientific claim and verification audit | #1324–#1342; #1385–#1388 | Keep claim status tied to evidence. The ACT DR6 `r < 0.016` citation correction, `k_CS=74` provenance qualification and tensor-ratio status corrections are recorded locally. The two beta pairs `(0.351°, 0.290°)` and `(0.331°, 0.273°)` remain unreconciled; no pair is selected without a source-level perturbative derivation. The Lean issue's warning about treating a structural-kernel boolean as a real Lean verdict is addressed locally by requiring and re-running a scoped compiler receipt, while theorem/Python correspondence still blocks promotion. |
| Issue index and cross-surface inventory | #1343, #1345–#1348 | The issue batches provide an index and measured divergence, not a quality ranking. A reproducible divergence ledger exists locally. Regenerate Git-index maps after staging path changes. Keep webspace and repository `src/` namespaces explicitly distinct. |
| Hosted agent governance and capability | #1344, #1349–#1355 | The issue findings concern a 74-agent hosted roster and prose-only permission declarations. The webspace skill export is not that roster. Do not synthesize effective permissions from prompt text; obtain a current, hash-linked configuration and execution-scope inventory before generating an authority table or asserting enforcement. |
| Application routes, states and formal-scope mapping | #1356–#1359 | These require a generated repository/product/route/run-state crosswalk. Counts and route labels must identify their snapshot and must not imply application health or formal equivalence. |
| Webspace braid, persona layer and governance | #1360–#1368 | Webspace-specific under the scope correction in #1384. Keep the Twelve's 5+7 design chronology explicit: persona design preceded the physics derivation, so it is not independent evidence for the geometry. Treat the five-strand reducer separately from the repository's retrieval-fusion helper. |
| Tori and Weave engineering | #1369–#1377, #1380, #1382 | Both implementations need independent evidence. Local Python gradient and causal-mask tests, longer-context ablations and Weave failure/empty-state checks do not establish JavaScript parity. The live Tori result and Python cyclic-copy result concern different tasks and must remain separate. The live Weave empty-receipt observation is an external discrepancy, not evidence that Product 44 has the same behavior. |
| Lineage, source of truth and reconciliation | #1378–#1384 | #1379 is the dependency gate. The steward has designated this repository as the source anchor; `ECOSYSTEM_SOURCE_CONTRACT.md` records that decision without equating the webspace braid with the Unitary Pentad. The scope correction in #1384 is supported by the exported JavaScript paths, but does not close live-build, release or Hugging Face tracking questions. |

## Findings from implementation comments

- **Tori, #1380:** The webspace's observed `mod74` constant-token task reported
  95.95–98.65% second-lap accuracy for Tori and 0% for RoPE across three
  seeds, with matched parameter counts. The Python longer cyclic-copy
  experiment at length 80 instead favored matched RoPE over Tori, while both
  solved the training-length task. These are different objectives,
  architectures and evaluation procedures; neither result cancels or
  generalizes to the other.
- **Tori gradients, #1373:** Browser finite differences reportedly matched the
  exported legacy bundle on the tested configurations. The check is not a CI
  gate and does not cover the separate `transformer3.js` implementation or
  every optional parameter. Keep the tested asset hash and exact tested
  configuration attached to any claim.
- **Weave empty results, #1371/#1382:** A reported live reconciliation of two
  empty worker receipts returned `agree`, confidence `1`, and no claims.
  `EMPTY` can still mean an answered observation of absence; the defect to
  test is whether the reducer mistakes an empty set of usable claims for
  agreement. Product 44 uses different state semantics, treats some emptiness
  as optional, and defines `TIMEOUT` as a worker-raised exception rather than
  a deadline guarantee. Do not force semantic parity by merely copying enum
  names.
- **Tensor-ratio heading, #1385:** The current local claim page no longer
  headlines the historical `r=0.097` value as the active result. Keep the
  historical bare output distinct from the approximately `0.0315`
  implementation output and from observational confirmation.
- **Birefringence and level provenance, #1386/#1387:** `74=5^2+7^2` is an
  arithmetic identity, not evidence of independent physical derivation or
  historical selection. The competing beta pairs, perturbative order and
  derivation remain explicit open questions in the local claim ledger.
- **Lean bridge, #1388:** The local closure pipeline no longer treats a
  caller-supplied `lean_check_passed` boolean as a compiler result. It requires
  a source- and toolchain-bound receipt, checks with the pinned Lean build and
  negative control, and keeps promotion blocked while theorem/Python
  correspondence is unverified. This does not implement the separate
  webspace multi-language translator or connect its output to the repository
  pipeline.

The public homepage displayed a notice that backend and model lanes were
paused due to exhausted integration credits. This is a report of the page's
visible text, not independent verification of billing state. A successful
static source-export request does not imply that backend actions, publishing
or authenticated editing are available.

## Ordered integration work

1. **Preserve the claim ledger first.** Keep corrected provenance and explicit
   open statuses synchronized; resolve the beta pair, tensor observable/pivot,
   and `k_CS` derivation only with source-backed mathematical or empirical
   evidence.
2. **Record the lineage boundary.** State that the webspace braid is a
   procedural descendant, not the Pentad's ontology. Preserve the human
   interface outside the reducer unless and until the steward explicitly
   changes that authority boundary. Do not edit live verdict rules as a side
   effect of documenting lineage.
3. **Use the adopted repository anchor.** The source contract now names the
   canonical claim, status, product and execution-spine records. The HF
   Navigator and Portal read status and product data at one GitHub commit and
   link each view to it. Keep the Base44 mirror/deployment conformance work
   open until its source is available at a revision that can be compared to
   these contracts and fixtures; a normative decision does not authenticate
   an external deployment.
4. **Conformance-test, not conflate, the two Tori implementations.** Freeze
   shared arithmetic vectors (position tables, periods, wrap behavior and
   parameter accounting), then report mismatches. Keep model benchmarks
   separate unless data, task, architecture, training budget and evaluation
   are truly matched.
5. **Define Weave semantics by evidence role.** Distinguish answered-empty,
   optional-empty, absent, degraded, failed and deadline-expired results.
   Test each worker and the all-empty/no-claim case. A timeout state must
   correspond to an enforced deadline before being described as one.
6. **Inventory the hosted agent roster from its authoritative source.** Obtain
   current `agent.jsonc` and manifest snapshots for every agent, verify hashes,
   then derive capability/authority tables and schema checks. Treat the six
   webspace emulators, the 22 skill files and the 74-agent roster as distinct
   inventories.
7. **Close issues only against acceptance evidence.** Keep separate receipts
   for repository tests, public source consistency, current deployed assets,
   authenticated hosted configuration and Hugging Face state. No one layer's
   green check substitutes for another's.

## Evidence boundaries

The following are supported: a public export with internally consistent
declared hashes; exact byte-level match of its 22 skill bodies to its mirror;
existence of the listed Tori, Weave and braid source paths; and the dated
browser observations recorded above. These do not establish source
authenticity, current application build provenance, all hosted agent
permissions, Hugging Face deployment parity, physical truth, or a successful
publication gate. Keep external issues open where their acceptance criteria
require any of those unverified properties.

### Sources

- GitHub issue batch: `https://github.com/wuzbak/Unitary-Manifold-/issues/1343`
  and issues #1324–#1388 cited above.
- Public source export: `https://axiomzerospc.org/machine-source.json`
  (generation and declared commit recorded in this report).
- Local implementation and scope: `12-AZ-IP/20-psicat-navigator/README.md`,
  `12-AZ-IP/43-az-geometric-tori-transformer/README.md`,
  `12-AZ-IP/44-axiomzero-weave/README.md`,
  `9-INFRASTRUCTURE/provenance/canonical_claim_ledger.json`,
  `docs/R_TENSION_FORMAL_STATUS.md`, and `docs/TRUTH_LAYER.md`.

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*

*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
