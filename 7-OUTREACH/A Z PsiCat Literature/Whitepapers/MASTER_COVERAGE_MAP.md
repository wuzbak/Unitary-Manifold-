# Master Coverage Map

**Purpose:** make the whitepaper program's current coverage, source perimeter,
and remaining work visible across the Unitary Manifold repository, the AxiomZero
IP portfolio, and external publication surfaces.

**Snapshot boundary:** repository commit
`fbd745261575f539fa43a387a3096fe41cec90d3`. The live AxiomZero webspace
machine-index sidecar returned build commit `97dafbb338600984f9c92e927abf31f6c0180244`,
generated 2026-12-28, with tree hash
`6954efb7893916da6a4f267b2bc7004a20e5a1802d9fd47d8f1bcf51e013748f`.
External search results were consulted 2027-01-01. This is a dated inventory,
not a claim that the remote ecosystem is static or exhaustively mirrored.

## What “coverage” means here

- **Focused paper:** the named subject has a source-bounded paper in this
  collection. It does not imply full review of every related file or result.
- **Partial:** a paper discusses the subject as one bounded example, but a
  standalone review is still warranted.
- **Mapped:** the asset or subject is inventoried here, but no dedicated paper
  has yet completed its claim/evidence/limitations treatment.
- **Unverified external state:** an external page, record, or content set could
  not be independently retrieved and checked in this pass.

The map uses repository source files as evidence of what the repository says
and implements. It does not treat tests, IP registry entries, TRL labels,
status badges, website copy, or publication as external proof of scientific,
clinical, social, or product efficacy.

## Existing paper set

The [collection index](README.md) links twenty-two current papers across the
seven requested categories. Four categories have at least a third focused paper. Their
current scope is:

| Category | Papers | Coverage boundary |
|---|---|---|
| Speculative Physics | [5D foundation](01-speculative-physics/01-5d-foundation-and-claim-boundaries.md); [orbifold photon zero mode](01-speculative-physics/02-orbifold-photon-zero-mode.md); [action-derived evolution](01-speculative-physics/03-action-derived-evolution-and-physical-time.md); [Walker-Pearson field equations](01-speculative-physics/04-walker-pearson-field-equations-and-reduction.md); [parameter matching](01-speculative-physics/05-standard-model-parameters-and-conditional-matching.md); [winding/topology](01-speculative-physics/06-winding-topology-and-sector-selection.md) | Formal perimeter, conditional KK claims, historical-versus-current equation comparison, parameter evidence audit, winding-sector assumptions, parity obstruction, and distinct coordinate-time results; not a full derivation audit |
| Computer Science and Applications | [computational evidence](02-computer-science-and-applications/01-repository-navigation-and-computational-evidence.md); [quantum simulation/XDiag](02-computer-science-and-applications/02-quantum-simulation-and-xdiag-bridge.md); [external platforms/provenance](02-computer-science-and-applications/03-external-platforms-and-publication-provenance.md) | Provenance, tests versus proof, one non-hardgate simulation lane, and a dated external-surface check |
| Human Biology and Consciousness | [biological models](03-human-biology-and-consciousness/01-biological-models-and-epistemic-boundaries.md); [MaleCNS bridge](03-human-biology-and-consciousness/02-malecns-connectome-evidence-bridge.md) | Selected application boundaries and one source-summary connectome bridge; not field-wide or clinical review |
| Systems Engineering | [evidence-carrying systems](04-systems-engineering/01-evidence-carrying-systems-and-execution.md); [execution spine](04-systems-engineering/02-execution-spine-artifacts-and-promotion.md); [46-product portfolio map](04-systems-engineering/03-axiomzero-ip-portfolio-and-evidence-boundaries.md) | Execution contracts, evidence promotion, and registry-level map of all 46 products; not per-product audit or deployment certification |
| Governance and Justice | [HILS/Pentad](05-governance-and-justice/01-hils-governance-and-justice-models.md); [social models](05-governance-and-justice/02-social-models-justice-and-legitimacy.md) | Framework separation and selected computational models; not real-world outcome validation |
| Arts and Humanities | [co-emergence/authorship](06-arts-and-humanities/01-coemergence-authorship-and-interpretation.md); [educational method](06-arts-and-humanities/02-educational-whitepapers-and-source-grounding.md) | Authorship, education, and source-grounding; not exhaustive review of the PsiCat literary corpus |
| Cosmos and Quantum | [cosmology/quantum status](07-cosmos-and-quantum/01-cosmology-quantum-claims-and-tests.md); [predictions/falsifiers](07-cosmos-and-quantum/02-cosmological-predictions-and-falsifiers.md); [cosmic birefringence](07-cosmos-and-quantum/03-cosmic-birefringence-mechanisms-and-falsifiers.md) | Selected predictions, data comparisons, polarization mechanisms, and falsifier boundaries; not complete cosmology or quantum-theorem audit |

## Scientific and applied research map

Current canonical scope and corrections should be read first in
[`../../STATUS.md`](../../../STATUS.md),
[`../../docs/TRUTH_LAYER.md`](../../../docs/TRUTH_LAYER.md),
[`../../FALLIBILITY.md`](../../../FALLIBILITY.md), and
[`../../proof/TIER_1_FORMAL.md`](../../../proof/TIER_1_FORMAL.md). Historical
registry labels and sprint receipts must not silently override them.

| Research lane | Representative repository sources | Current collection status | Additional focused papers needed |
|---|---|---|---|
| 5D metric, KK reduction, orbifold and photon origin | `proof/TIER_1_FORMAL.md`; `1-THEORY/DERIVATION.md`; `1-THEORY/UNIFICATION_PROOF.md`; `docs/TRUTH_LAYER.md` | Focused / partial | Derivation-by-derivation scope and assumptions; orbifold boundary conditions beyond the single zero-mode obstruction |
| Action, radion, and physical-time evolution | `docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`; `docs/physics/PLANAR_RADION_DYNAMICS.md`; `src/physics/planar_radion/` | Partial | Extend beyond the new scope paper into full-sector equations, nonlinear/backreaction conditions, constraint compatibility, and the still-open relaxation-law obligation |
| Standard Model parameters and UV matching | `1-THEORY/UNIFICATION_PROOF.md`; `1-THEORY/THREE_SECTOR_ARCHITECTURE.md`; `docs/TRUTH_LAYER.md`; `docs/YUKAWA_PARAMETERIZATION_AUDIT.md` | Focused / partial | Parameter-chain audit, conditional assumptions, independent gauge kinetic coefficients, and the postulated rather than action-derived \(N_c/K_{CS}\) relation |
| Winding, topology, braid correspondence, and uniqueness | `1-THEORY/WINDING_NUMBER_DERIVATION.md`; `1-THEORY/BRAID_CORRESPONDENCE_AUDIT.md`; `1-THEORY/NW_UNIQUENESS_STATUS.md`; `src/core/nw5_pure_theorem.py` | Focused / partial | What is arithmetic identity versus sector selection, uniqueness, or physical derivation; open external braid/operator correspondence |
| Cosmology, CMB, and inflation | `src/core/`; `3-FALSIFICATION/`; `docs/TRUTH_LAYER.md` | Partial | Independent amplitude/transfer issue, input provenance, uncertainty, branches, and testable predictions |
| Birefringence and gravitational waves | `3-FALSIFICATION/PREREGISTRATION/`; `src/core/`; `docs/CLAIM_MASTER_BOARD.md` | Partial | Separate canonical/derived branches, calibration/systematic assumptions, and prospective LiteBIRD/GW tests |
| Quantum foundations, black holes, and thermodynamics | `1-THEORY/QUANTUM_THEOREMS.md`; `1-THEORY/THEOREM_REGISTRY_V14.md` | Partial | Theorem-by-theorem audit of assumptions, derivation status, software checks, and external literature |
| Particle/flavor, cold fusion, materials, and other speculative extensions | `src/atomic_structure/`; `src/cold_fusion/`; `src/materials/`; `4-IMPLICATIONS/` | Mapped | Separate model calculations from mechanisms and measurements; identify the explicit non-derivations and falsifiers |
| Biology, medicine, genetics, ecology, climate, marine, and neuroscience | `src/biology/`; `src/medicine/`; `src/genetics/`; `src/ecology/`; `src/climate/`; `src/marine/`; `src/neuroscience/` | Partial | Dedicated domain papers and dataset-by-dataset provenance/validation; the existing biology entry is not a clinical or field-wide review |
| Governance, justice, recycling, and social application models | `5-GOVERNANCE/`; `src/governance/`; `src/justice/`; `recycling/` | Partial | Independent normative assumptions, jurisdiction-specific evidence, and outcome evaluation |
| Quantum simulation and applied computational research | `src/quantum/`; `12-AZ-IP/31-az-braided-qubit-ansatz-studio/`; `12-AZ-IP/43-az-geometric-tori-transformer/` | Partial | Distinguish algorithm/software tests, simulated outputs, hardware execution, and empirical physics |

## AxiomZero IP and application portfolio

The repository's [canonical IP registry](../../../12-AZ-IP/README.md) lists **46
software products/surfaces**. This is an inventory of what the repository
registers, not an independent readiness assessment. Product TRL and test-count
fields remain attributed to that registry; they do not establish deployment,
efficacy, safety, scientific truth, or independent verification.

| Product family | Registry range | Representative subject matter | Whitepaper allocation |
|---|---|---|---|
| Core OS, kernels, governance, and scientific systems | 01–05 | Axiom OS, AZ-KERNEL, EIGE, UM-SOS, UOS | Product-family case studies with integration, permission, reliability, and deployment evidence |
| Synthesis, engines, domain tools, and falsification surfaces | 06–19 | Omega/Holon, Journalist, Terra/Lithos, Delphi, Oracle, reader/visualization, Falsification Observatory | Evidence and validation papers; separate live-data, observation, and model claims |
| PsiCat and local application surfaces | 20–27 | Navigator, geo-monitor, SGE, DM assistant, browser, simulator, UM-ARTS, local workbench | Navigator/control-plane, safety/reliability, user-facing application, and operational-limit case studies |
| Applied-science and research tooling | 28–44 | Calorimetry, materials/polariton, quantum, accessibility, retrieval, formal verification, data, media/learning, transformer, Weave | Product-to-research traceability; measured data versus synthetic/input demonstrations; explicit non-hardgate boundaries |
| Portfolio clients | 45–46 | Desktop and Android suites | Offline/local data boundaries, supported workflows, installation limits, model use, and readiness evidence |

Related shared surfaces include `12-AZ-IP/lib/az_ip_common/`, `12-AZ-IP/tools/`,
Product 01's API/UI/MCP/memory layers, and Product 20's Navigator/control
plane. The
[execution-spine convergence charter](../../../9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md)
is the authority for shared execution architecture. The next product papers
should sample coherent families without implying that one case study reviews
all products.

### IP and provenance records are a separate layer

`12-AZ-IP/IP_REGISTRY.json`, `FINGERPRINT_MANIFEST.md`,
`PORTFOLIO_LICENSE_SCHEDULE.md`, notices, and product READMEs describe
registered assets, hashes, licenses, and project state. They are provenance
and governance materials, not proof of ownership conclusions, functionality,
deployment, safety, or scientific validity. Future papers should explain this
separation directly and cite exact asset records rather than treating a
registration or fingerprint as a result.

## External AxiomZero surfaces

External records were queried during this pass. The evidence below is
deliberately limited to what was directly retrievable or independently
indexed; it does not assert that every account item, version, or page was
reviewed.

| Surface | Observed material | Evidence date/revision | Coverage status and boundary |
|---|---|---|---|
| [axiomzerospc.org](https://axiomzerospc.org/) | Public company/webspace front door; exposes machine-readable guidance and index artifacts | [`machine-hashes.json`](https://axiomzerospc.org/machine-hashes.json) reports build time 2026-12-28, commit `97dafbb338600984f9c92e927abf31f6c0180244`, tree hash `6954efb7893916da6a4f267b2bc7004a20e5a1802d9fd47d8f1bcf51e013748f`; `machine-index.md` lists 4,919 included files and detailed route/function/entity/workflow/agent/SBOM counts below | Partial external structure inventory. The webspace's own `agent-guide.txt` says the repository is authoritative for framework numbers, and warns that its source is not fully accurate. Index counts and page descriptions are self-reported metadata, not independent validation of implementations |
| [Repository Hugging Face deployment bundles](../../../hf-spaces/README.md) | Fifteen Space entries; one marked LIVE and fourteen CODE READY in the local README. Individual package READMEs include `axiomzero` namespace links and a knowledge dataset | Pinned repository source; status not independently checked against live Spaces | Local deployment plan/state only. It is not a current remote inventory, and its namespaces do not match all search-indexed `Wuzbak` pages |
| [Hugging Face account](https://huggingface.co/Wuzbak) | Search-indexed profile describes AxiomZero affiliation; search surfaced `tori-transformer` and `axiomzero-webspace` Spaces | Results indexed 2026-12-24 and consulted 2027-01-01; direct profile fetch failed in this environment | Partial and unverified account-wide coverage. Search results are not a complete API listing; no public model repositories were identified by the indexed profile result. Each Space requires separate source/revision, data, execution, and claim review |
| [Tori Transformer Space](https://huggingface.co/spaces/Wuzbak/tori-transformer) | Search-indexed description says browser-run transformer/operator suites, no server/key/checkpoint | Search result 2026-12-24; direct Space fetch not performed | Descriptive listing only; not independent verification of browser behavior, test results, model quality, or a physical interpretation |
| [AxiomZero Public Twin Space](https://huggingface.co/spaces/Wuzbak/axiomzero-webspace) | Search-indexed result reports a local deterministic lane and 7/7 self-tests, with model lane unconfigured | Search result 2026-12-24; direct Space fetch not performed | Self-test description only; not a substitute for source review or independent execution, and not an endorsement |
| [Zenodo concept DOI](https://doi.org/10.5281/zenodo.19584531) | The pinned source had `CITATION.cff` v34.0 and both local `.zenodo.json` files v35.7; the dependent release-metadata layer aligns the local candidate to v38.9 | Local metadata candidate only; it is not evidence that a new public version was deposited | **Current Zenodo landing metadata/files remain unverified.** Local edits do not update a public deposit. Verify the live record's version, files, metadata, access state, and relation to current canonical sources before citing claims from the deposit |

The machine-index snapshot identifies itself as generated data and includes
its own hashing and limitation disclosures. It reports 4,919 files in the
webspace payload but does not mean 4,919 scientific claims have been checked.
The website's `/agent-guide.txt` also says the knowledge exchange is a
steward-reviewed register/protocol, not an operating marketplace, and that
pending submissions are not accepted knowledge. Those boundaries should be
preserved if the site is described in future papers.

The reported machine-index counts are a useful **webspace-structure inventory**
to preserve as a dated snapshot:

| Webspace index class | Reported count |
|---|---:|
| Front-end routes / redirect routes | 139 / 102 |
| Page files (total; routed; embedded tabs; orphaned) | 194; 125; 69; 0 |
| Component, hook, and library module files | 2,127; 86; 1,168 |
| Backend functions | 260 |
| Entities and fields | 204; 2,791 |
| Workflows and steps (55 scheduled) | 57; 115 |
| Agents and agent skills | 74; 22 |
| Shared modules and connectors | 111; 5 |
| Secret names / secret values published | 18 / 0 |
| SBOM packages / copyleft packages | 960 / 15 |

These are machine-index declarations from the 2026-12-28 webspace build, not a
fresh code audit. The index states that records and secret values are excluded;
this paper did not inspect the 49 MB source payload.

The local PsiCat literature includes a 2026-11-05 portfolio manuscript,
[*AxiomZero Applied Sciences and Intellectual Properties*](../Books/book-57-axiomzero-applied-sciences-and-intellectual-properties.md),
whose declared mainline baseline is `d9efc894947c8b45e584e74ed59ff809d407fb52`
and whose catalog census covers Products 01–45. The current pinned registry
lists 01–46. This is a revision-bounded difference, not a reason to silently
rewrite the earlier manuscript or blend its separately pinned proposed-branch
material into current mainline coverage.

## Coverage gaps and next publication waves

The next work is not to label every product or claim "covered." It is to turn
the mapped lanes into paper-level, source-traceable reviews:

| Priority | Proposed paper | Main source set | Minimum completion evidence |
|---|---|---|---|
| 1 | Action-derived evolution beyond the restricted results | `docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`; `docs/physics/PLANAR_RADION_DYNAMICS.md`; current `docs/TRUTH_LAYER.md` | Extend the new scope paper into full-sector equations, nonlinear/backreaction conditions, constraint compatibility, and the still-open relaxation-law obligation |
| 2 | Standard Model parameters and conditional UV matching | Current truth layer; `1-THEORY/UNIFICATION_PROOF.md`; parameter-specific source modules and tests | Trace every inference and independent coefficient, distinguish postulate/fit/conditional derivation, name counterexamples and remaining UV selection |
| 3 | Winding/topology and sector selection | Winding derivation, braid correspondence audit, uniqueness status, current source modules | Separate exact arithmetic, model mapping, boundary conditions, observational selection, and uniqueness |
| 4 | AxiomZero product-family case studies | `12-AZ-IP/README.md`; product READMEs; execution-spine charter; shared infrastructure | Review one representative product per family, then add product-specific papers where behavior, risks, data, or claims materially differ |
| 5 | PsiCat Navigator, RAG, and human-supervised research | Product 20, Axiom OS, provenance, research/workflow surfaces, public machine index | Trace retrieval, citations, model boundaries, local/remote lanes, human gates, known gaps, and what tests establish |
| 6 | Direct external-surface verification and synchronization audit | Website machine index/hashes/agent guide; all exact HF Space snapshots; Zenodo current landing record and local metadata | Directly verify current deployments, namespace, revision and content; resolve Zenodo metadata drift; reconcile against a pinned repository revision without treating mirrors as validation |
| 7 | Data and measurement products | Products 15, 19, 21, 28–30, 36–40; data source/validation docs | For each selected instrument, identify actual input, source vintage, uncertainty, synthetic/mock controls, failure behavior, and independent validation needs |
| 8 | Climate/ecology/marine and earth systems | `src/climate/`, `src/ecology/`, `src/marine/`, Products 11–12 and 21 | Domain-specific external data and model validation; no derivation-by-analogy claim upgrade |
| 9 | Materials, cold fusion, and laboratory-facing applications | `src/materials/`, `src/cold_fusion/`, lattice-dynamics, Products 28–30 and 37 | Document model/experimental boundary, reproducible protocol, null controls, measured data, and falsifiers |
| 10 | Governance, justice, and public-benefit evaluation | EIGE, Pentad, justice/governance sources, website public-benefit records | State normative assumptions and independent outcome measures; software scores do not establish legitimacy or fairness |
| 11 | Quantum foundations and hardware boundary | Quantum theorem sources, `src/quantum/`, Product 31, XDiag bridge | Theorem-by-theorem status plus software/simulation/hardware separation and source-backed comparisons |
| 12 | PsiCat books/articles and humanities corpus | `7-OUTREACH/A Z PsiCat Literature/`; webspace literature index; provenance conventions | Inventory by work/revision, preserve source lineage, distinguish original work from grounded rewrites, and sample claims without asserting corpus-wide review |

These are **planned coverage areas**, not completed papers. A lane becomes
paper-covered only after a focused paper names its revision, exact source
paths, evidence class, assumptions, alternatives, limitations, and review
status. External review and independent reproduction remain separate gates.

## Operating rules for future additions

1. Use current status/truth sources before historical descriptions; note
   source revision and retrieval date.
2. Read product, branch, website, HF, and Zenodo records as distinct source
   surfaces. Do not silently harmonize divergent content or mark a mirror
   canonical without a provenance chain.
3. Keep mathematical proof, symbolic identity, finite computation, software
   tests, empirical observation, model output, and analogy in separate
   evidence classes.
4. For external literature, state the precise contextual/methodological/data
   role and what it does not establish about AxiomZero.
5. Promote only specific papers to internally reviewed after source and link
   checks. External peer review, deployment validation, and physical/clinical
   confirmation must be stated independently.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
