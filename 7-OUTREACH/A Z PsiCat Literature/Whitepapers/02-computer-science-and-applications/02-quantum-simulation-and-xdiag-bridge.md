---
paper_id: 02-computer-science-and-applications-02
category: computer-science-and-applications
type: original-commissioned-whitepaper
version: 1
title: "Quantum Simulation and the XDiag Bridge"
date: 2027-01-01
metadata: "PsiCat Whitepaper v1 · Series/Season One"
commissioned_tag: "AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai."
original_work_provenance: "Newly synthesized for this commission; not a Substack rewrite."
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
---

# Quantum Simulation and the XDiag Bridge

**Date:** 2027-01-01  
**Metadata:** *PsiCat Whitepaper v1 · Series/Season One*  
**Commissioned tag:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.  
**Original-work provenance:** Newly synthesized for this commission; not a Substack rewrite.  
**Source revision:** `fbd745261575f539fa43a387a3096fe41cec90d3` (checked-out mainline snapshot)

> **Scope note.** This paper explains software engineering in the repository’s KK-VQE, Fermi–Hubbard, and XDiag-adjacent lane. It does not report a quantum-hardware experiment, XDiag production deployment, or physical confirmation. The lane is explicitly adjacent and non-hardgate.

## Table of contents

- [Middle-school introduction](#a-middle-school-readable-introduction)
- [Three lanes and data path](#1-three-related-lanes)
- [Contract, routing, and memory](#3-interoperability-contract-and-parity-fields)
- [Claim/evidence boundary](#5-claimstatusevidence-table)
- [Limits and reproducibility](#8-limits-and-failure-modes)
- [Glossary and source register](#glossary)

## A middle-school-readable introduction

Suppose several people want to estimate the behavior of particles moving among rooms. One team may write the exact rules on a classroom whiteboard. Another team may use a separate computer program to solve the same rules. For the programs to compare answers, they need the same room layout, the same particle rules, and an agreed way to record results.

The Unitary Manifold repository follows that idea. It has:

- a classical KK-VQE-style matrix calculation;
- a Fermi–Hubbard model with fermion-to-qubit mappings;
- Trotterized time evolution and observable reporting;
- an interchange contract for sending a model specification to XDiag and receiving results back;
- checks called “parity gates” that compare numerical answers.

These are useful software layers. They do not become proof of the physical theory merely because a function exists, a test passes, or a report says “engineering complete.”

## 1. Three related lanes

### KK-VQE

`src/quantum/kk_vqe.py` builds a small Kaluza–Klein Hamiltonian from a radius, qubit count, winding parameters, and Chern–Simons level. It represents the ansatz as a unitary matrix assembled from Ry rotations and CNOT gates, prepares a trial state, estimates the energy, and uses SciPy BFGS minimization. Exact NumPy diagonalization supplies a comparison state and fidelity.

The implementation is explicitly a **classical simulation** of VQE-style behavior. It may translate conceptually to a quantum circuit framework, but translation is not execution. The separate core module `src/core/kk_vqe.py` also provides a Sturm–Liouville-style numerical lane.

### Fermi–Hubbard

`src/quantum/fermi_hubbard.py` defines a spinful 1D Fermi–Hubbard Hamiltonian: nearest-neighbor hopping, on-site interaction, and chemical potential. `src/quantum/fermion_mapping.py` converts fermionic terms to Pauli operators using Jordan–Wigner or Bravyi–Kitaev mappings. `src/quantum/fh_solver.py` has sector-aware exact diagonalization and Bethe-Ansatz comparison for a 2-site reference case.

`src/quantum/fh_lattice.py` extends the model to 1D chains, 2D square lattices, 3D cubic lattices, a 12-site KK braid ring, and custom adjacency graphs. The KK ring is an adjacent modeling construction: it uses a `(5,7)` ring-shaped topology, not evidence that a physical 5D lattice has been realized.

### XDiag interoperability

`src/quantum/xdiag_bridge/` is a compatibility layer. It does not replace the UM implementation with XDiag at the model-building level. Instead, it:

1. creates a versioned specification;
2. serializes normal-ordered fermionic Hamiltonian terms;
3. sends or exports the payload;
4. accepts a supplied external result;
5. performs parity checks;
6. writes a manifest-bearing adjacent artifact.

The real XDiag package may be absent. Production health checks and mock solvers exercise the UM-side contracts or deterministic examples; they do not prove a live installed-backend run.

## 2. Stepwise software data path

### Step 1 — Choose the model

For the basic spinful Fermi–Hubbard lane, `build_fermi_hubbard_1d()` stores site count, hopping \(t\), interaction \(U\), chemical potential \(\mu\), and periodicity. The lattice modules instead retain an adjacency graph and geometry label.

### Step 2 — Build the operator

`fermionic_terms()` produces normal-ordered terms for hopping, double occupancy, and chemical potential. The mode layout is two spin modes per site:

- even modes: spin-up;
- odd modes: spin-down.

### Step 3 — Map to qubits

`fermion_terms_to_qubit_terms()` applies Jordan–Wigner (`jw`) or Bravyi–Kitaev (`bk`). The Pauli-string pipeline simplifies coefficients and operators. BK exact mapping has a documented bounded verification lane at six modes or fewer, preventing that parity-verification path from silently expanding.

### Step 4 — Initialize and evolve

`ExecutionConfig` carries total time, Trotter steps, mapping, backend label, and shots. `run_time_evolution()` builds the Pauli Hamiltonian matrix, divides the evolution interval into \(dt=\text{total time}/\text{Trotter steps}\), constructs `expm(-i dt H)`, starts from an alternating half-filling Néel-like state, renormalizes after each step, and records observables.

The observable snapshots contain charge density, spin density, double occupancy, and staggered magnetization. Their definitions are in `src/quantum/observables.py`.

### Step 5: Choose simulator or disclosed adapter

The default `backend="simulator"` uses NumPy `expm` and reports `hardware_emulated=False`, with device `"numpy_expm"`. A different backend label activates a supplied hardware adapter or the built-in `MockHardwareAdapter`. The mock reports queue and compile metadata, `hardware_emulated=True`, and a mock device name. It is emulation, not measured quantum-hardware execution.

### Step 6 — Export or ingest through XDiag

`export_um_to_xdiag()` creates `XDiagBridgeSpec` and serializes each Hamiltonian term as a coefficient plus creation/annihilation operator list. `ingest_xdiag_to_um_artifact()` requires `eigenvalues` and `observables`, then produces an artifact manifest and spectra with explicit backend fields.

The contract’s `hardware_emulated` field is separate from the result’s availability. A bridge artifact may be valid syntactically while the external solver that produced its values did not run, was unavailable, or was mocked.

## 3. Interoperability contract and parity fields

`XDIAG_UM_SCHEMA_VERSION` is `1.0.0`. Strict schema checks reject a different exact version, while a non-strict check rejects incompatible major versions. The contract combines:

| Contract section | Representative fields |
|---|---|
| Lattice | `n_sites`, `n_modes`, `periodic` |
| Couplings | `hopping_t`, `interaction_u`, `chemical_potential` |
| Sector | `particle_number`, `spin_projection` |
| Observables | `charge_density`, `spin_density`, `double_occupancy`, `staggered_magnetization` |
| Evolution | `total_time`, `trotter_steps`, `mapping`, `backend`, `shots` |
| Provenance | `source`, UTC timestamp, repository, revision, steward fields, notes |

The deterministic run ID hashes the serialized contract and includes model size, mapping, duration, Trotter steps, and a digest. Provenance does not prove validity; it makes the originating parameters and revision more inspectable.

The parity gate requires:

- `ground_energy`;
- `first_gap`;
- `staggered_magnetization`.

It compares optional metrics when both sides supply them:

- `charge_gap`;
- `spin_gap`;
- `double_occupancy`.

Default absolute tolerances are \(10^{-8}\) for energies and gaps and \(10^{-6}\) for observables. The report stores per-metric UM value, XDiag value, absolute delta, tolerance, and pass status. Required missing fields are fail-fast; one failed required or optional metric makes the report fail.

This is a numeric consistency contract, not a proof that XDiag and UM implement identical physical assumptions under every basis, boundary condition, or machine precision.

## 4. Routing and memory thresholds

The geometry-aware router in `fh_lattice_routing.py` reports three routes:

| Route | Meaning | Default threshold |
|---|---|---|
| `um_exact_dense` | UM dense exact diagonalization | At or below 12 spin-orbital modes |
| `bridge_crosscheck` | UM and XDiag cross-validation | Between the dense and sparse thresholds |
| `xdiag_sparse` | Sparse XDiag-oriented route | At or above 24 modes |

A memory override sends the run to `xdiag_sparse` if the dense Hamiltonian exceeds the budget. Default memory guidance is:

- warning threshold: 0.10 GB;
- dense hard budget: 1.0 GB;
- per-sector budget: 0.25 GB;
- an attempted exact-dense route above 4 GB triggers a hard preflight error.

Dense memory is estimated for a complex128 full Hilbert-space matrix. A spinful `n_sites` model has `n_modes = 2*n_sites` and Hilbert dimension \(2^{n_modes}\). A 12-site ring therefore has 24 modes and a \(2^{24}\)-state nominal dimension.

Geometry-specific configurations tighten or change thresholds. In the lower-level bridge router, the default simple thresholds are 12 modes for UM exact dense, 14 modes for the start of XDiag sparse, and the middle region for cross-checking. This illustrates why reviewers must use the exact routing module and configuration under test rather than assuming one universal cutoff.

## 5. Claim/status/evidence table

| Claim | Evidence location | What is supported | What is not supported |
|---|---|---|---|
| KK-VQE has an implemented classical matrix/simulator lane. | `src/quantum/kk_vqe.py`, `tests/test_kk_vqe.py` | A small Hamiltonian can be built and compared with exact diagonalization; variational and exact energies can be computed. | A real photonic, superconducting, trapped-ion, or other quantum-hardware run. |
| Fermi–Hubbard software is implemented. | `src/quantum/fermi_hubbard.py`, `src/quantum/fermion_mapping.py`, `src/quantum/fh_solver.py` | Hamiltonian terms, mappings, sector exact-diagonalization, and observables exist as software. | Experimental realization or confirmation of a physical Hubbard model. |
| Evolution may run simulator-first. | `src/quantum/execution.py`, `tests/test_fermi_hubbard_execution.py` | Trotter evolution, normalized states, histories, and simulator/manifests can be generated. | Hardware timing or queue behavior from the mock adapter. |
| Routing is deterministic and memory-aware. | `src/quantum/fh_lattice_routing.py`, `src/quantum/fh_lattice.py` | Given model size and configuration, a route and memory estimate are produced. | Evidence that the estimate matches every operating environment or solver implementation. |
| A versioned UM↔XDiag contract exists. | `src/quantum/xdiag_bridge/contract.py`, `tests/test_xdiag_bridge.py` | Payload fields, schema guards, stable run IDs, and round-trips can be tested. | Successful external XDiag execution or empirical physics agreement. |
| Numeric parity can be checked. | `src/quantum/xdiag_bridge/parity.py`, `tests/test_xdiag_bridge_production.py` | Required/optional metrics can be compared with explicit tolerances. | Unbounded equivalence, model correctness, or proof of a Hamiltonian’s real-world validity. |
| A production-ready XDiag result has not been demonstrated here. | `src/quantum/pillar716_xdiag_production_stub.py`, `STATUS.md` | The repository clearly names a mock/real-install boundary and requires a real XDiag install. | A real XDiag benchmark or hardware-backed result. |

## 6. Tests and evidence boundaries

The principal repository test pointers are:

- `tests/test_kk_vqe.py`;
- `tests/test_fermi_hubbard_model.py`;
- `tests/test_fermi_hubbard_execution.py`;
- `tests/test_fermi_hubbard_benchmarks.py`;
- `tests/test_xdiag_bridge.py`;
- `tests/test_xdiag_bridge_production.py`;
- `tests/test_pillar751_xdiag_bridge_parity_formal_proof.py`;
- `tests/test_pillar716_xdiag_production_stub.py`.

These tests cover matrix shapes, mappings, normalization, observable histories, mock hardware labels, schema round trips, missing-field failures, parity pass/fail behavior, route selection, and scaffold status.

They support bounded software statements. A test can encode one reference model or mock data and may miss a real external dependency. A passing implementation test does not change `proof/TIER_1_FORMAL.md`, `docs/TRUTH_LAYER.md`, or the core claim/evidence ladder.

`STATUS.md` explicitly lists the Fermi–Hubbard lane and XDiag bridge as adjacent engineering lanes, with the XDiag lane marked **ENGINEERING_COMPLETE (non-hardgate; steward approval granted)**. That label describes repository engineering status. It does not create Tier-1 closure.

## 7. The exact adjacent/non-hardgate boundary

The lane is excluded from the isolated formal surface by `proof/TIER_1_FORMAL.md`, which says that the Tier-1 directory is not a complete map and that adjacent research tracks are intentionally outside it. `docs/TRUTH_LAYER.md` maintains the broader foundation reassessment and open obligations. The Execution Spine Convergence Charter identifies `src/quantum/` as an adjacent execution consumer and declares that:

- artifact and health fields do not themselves constitute promotion;
- optional backends must remain explicit;
- no hardgate physics promotion may arise from infrastructure work;
- promotion needs receipt-backed benchmark evidence.

This is why the XDiag artifact carries fields such as `hardware_emulated`, `optional_backend`, and promotion eligibility. The lane may improve reproducibility and software interoperability, but it is not an independent certificate of 5D geometry, KK masses, Fermi–Hubbard physical realization, or experimental confirmation.

## 8. Limits and failure modes

### No hardware confirmation

The KK-VQE implementation performs dense NumPy/SciPy simulation. The Fermi–Hubbard execution lane defaults to NumPy and has a mock hardware adapter. It does not claim a physical quantum device run.

### Optional XDiag dependency

A real XDiag installation is not guaranteed merely because a bridge module exists. The repository names XDiag as optional and environment-dependent. A scaffold or mock result must remain visibly marked as such.

### Dense-matrix scaling

Full Hilbert-space matrices grow exponentially. Memory estimates use a matrix model and 16 bytes per complex128 element. They are planning estimates, not guarantees for sparse solvers or partitioned states. Preflight warnings do not replace capacity planning.

### Model and mapping mismatch

Jordan–Wigner and Bravyi–Kitaev mappings must be compared in consistent bases. The model stores occupancy and sector assumptions; bridge payloads must preserve those assumptions. Schema compatibility alone does not reconcile basis ordering, boundary conditions, particle sectors, or units.

### Parity tolerance is narrow, not semantic

An exact or near-exact numerical agreement shows that two implementations returned close values for selected metrics. It does not demonstrate that the Hamiltonian is derived from a physical principle or that the external problem was solved with sufficient convergence.

### Backend and mock ambiguity

The phrase “hardware” in a manifest is not enough. Its `hardware_emulated` value, adapter identity, execution logs, and source data determine whether it denotes real execution or a placeholder.

### Branch and revision limits

This paper is based on the checked-out mainline revision. The commissioning scope note reports 1,163 remote branch refs and no comprehensive reconciliation of those branches. Those branches are not treated as canonical here, and no unmerged branch-only result is promoted.

## 9. Reproducibility pointers

No tests or hardware runs are claimed to have occurred for this whitepaper.

For future local inspection, start with:

- `docs/computational/kk_vqe.md`;
- `src/quantum/kk_vqe.py`;
- `src/quantum/fermi_hubbard.py`;
- `src/quantum/fermion_mapping.py`;
- `src/quantum/fh_solver.py`;
- `src/quantum/execution.py`;
- `src/quantum/fh_lattice.py`;
- `src/quantum/fh_lattice_routing.py`;
- `src/quantum/xdiag_bridge/contract.py`;
- `src/quantum/xdiag_bridge/parity.py`;
- `src/quantum/xdiag_bridge/routing.py`;
- `src/quantum/xdiag_bridge/workflow.py`;
- `STATUS.md` side-project status;
- `proof/TIER_1_FORMAL.md`;
- `docs/TRUTH_LAYER.md`;
- `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`.

A reproducibility record should state the exact revision, selected test files or functions, Python/dependency versions, simulator versus mock versus real adapter, whether XDiag was installed, the mapping, lattice, sector, tolerances, Trotter steps, memory estimate, skips, failures, and observed artifacts. A focused subset is not whole-repository evidence.

## Glossary

- **Adjacent lane:** Engineering or research work not promoted to core/hardgate physics status.
- **Artifact:** A structured record containing manifest, model or execution parameters, outputs, provenance, health checks, and promotion metadata.
- **Hardgate:** A designated core repository claim/evidence path; a status label is not a substitute for derivation or observation.
- **Hubbard Hamiltonian:** A fermion model with particle hopping and on-site interaction.
- **Jordan–Wigner:** A mapping from fermionic operators to Pauli operators.
- **Bravyi–Kitaev:** An alternative fermion-to-qubit mapping with different operator support and basis organization.
- **Mock hardware:** A deterministic substitute that emulates an interface or timing fields without real device execution.
- **Parity:** Numerical agreement between selected metrics across two implementations, subject to explicit tolerances.
- **Simulator:** A classical implementation that computes a quantum-like state or evolution numerically.
- **Trotterization:** Approximation of a time evolution operator by repeated short steps.
- **VQE:** Variational Quantum Eigensolver, a variational method that optimizes a parameterized trial state against an energy expectation.
- **XDiag:** An open-source exact-diagonalization package for quantum many-body systems; official capabilities should be distinguished from this repository’s optional bridge.

## Appendix A — Recommended reading sequence

1. Read `STATUS.md`’s side-project table.
2. Read `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md`, especially the adjacent quantum and sanity sections.
3. Read `proof/TIER_1_FORMAL.md` and the foundation reassessment in `docs/TRUTH_LAYER.md`.
4. Inspect `src/quantum/kk_vqe.py`, `src/quantum/fermi_hubbard.py`, and `src/quantum/execution.py`.
5. Inspect the lattice routing and memory modules.
6. Trace `contract.py → workflow.py → parity.py → routing.py`.
7. Inspect named tests and the production stub before interpreting a result.

## Appendix B — Source register

| Repository path | Role in this paper |
|---|---|
| `STATUS.md` | Side-project status and adjacent engineering labels |
| `proof/TIER_1_FORMAL.md` | Formal scope and exclusion of adjacent tracks |
| `docs/TRUTH_LAYER.md` | Foundation reassessment and open/retained boundaries |
| `docs/computational/kk_vqe.md` | KK-VQE computational documentation |
| `9-INFRASTRUCTURE/EXECUTION_SPINE_CONVERGENCE_CHARTER.md` | Execution-spine contract and adjacent quantum lane rules |
| `src/quantum/kk_vqe.py` | Classical KK-VQE-style implementation |
| `src/quantum/fermi_hubbard.py` | 1D Fermi–Hubbard model |
| `src/quantum/fermion_mapping.py` | Jordan–Wigner and Bravyi–Kitaev mappings |
| `src/quantum/fh_solver.py` | Exact sector diagonalization and Bethe reference |
| `src/quantum/execution.py` | Simulator-first evolution and adapter/manifest behavior |
| `src/quantum/observables.py` | Spin/charge/double-occupancy/staggered observables |
| `src/quantum/benchmarks.py` | TDVP-style parity and scaling benchmark helpers |
| `src/quantum/fh_lattice.py` | Multi-geometry lattice models and memory estimates |
| `src/quantum/fh_lattice_routing.py` | Route zones, memory budgets, and preflight checks |
| `src/quantum/xdiag_bridge/contract.py` | Versioned UM↔XDiag specification |
| `src/quantum/xdiag_bridge/parity.py` | Required/optional parity metrics and tolerances |
| `src/quantum/xdiag_bridge/routing.py` | Simple deterministic bridge routing thresholds |
| `src/quantum/xdiag_bridge/workflow.py` | Export, ingest, artifact, and health-check workflow |
| `src/quantum/pillar716_xdiag_production_stub.py` | Explicit mock XDiag scaffold and real-install boundary |
| `tests/test_kk_vqe.py` | KK-VQE test pointer |
| `tests/test_fermi_hubbard_model.py` | Fermi–Hubbard model test pointer |
| `tests/test_fermi_hubbard_execution.py` | Simulator/mock execution test pointer |
| `tests/test_fermi_hubbard_benchmarks.py` | Observable and scaling benchmark test pointer |
| `tests/test_xdiag_bridge.py` | Bridge contract, ingest, artifact, and routing tests |
| `tests/test_xdiag_bridge_production.py` | Extended parity and production-health contract tests |

## Further reading — repository

- `FALLIBILITY.md` — open problems and claimed limitations.
- `docs/CLAIM_MASTER_BOARD.md` — claim-level status tracking.
- `src/quantum/` — adjacent simulation implementation and tests.
- `src/quantum/xdiag_bridge/` — interoperability implementation.
- `docs/navigation/REPOSITORY_MAP.md` — canonical, historical, and archive map.

## External sources — methods and context

These sources clarify general VQE, software interoperability, or exact-diagonalization practice. None establishes an Unitary Manifold claim.

1. **Peruzzo, A., et al. (2014), “A variational eigenvalue solver on a photonic quantum processor.”** _Nature Communications_ 5, 4213. [DOI: 10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213). **Role:** primary-peer-reviewed background for variational eigenvalue optimization on a photonic processor. **Limits:** it does not document this repository’s KK Hamiltonian, no hardware run is claimed here, and it does not validate Unitary Manifold physics.
2. **Wietek, A., et al. (2026), “XDiag: Exact diagonalization for quantum many-body systems.”** _SciPost Phys. Codebases_ 70. [DOI: 10.21468/SciPostPhysCodeb.70](https://doi.org/10.21468/SciPostPhysCodeb.70). **Role:** verified publication describing XDiag’s C++/Julia implementation, sparse and symmetry-aware algorithms, and exact-diagonalization functions. **Limits:** it is software-method context and does not establish that XDiag is installed or used by this repository.
3. **XDiag Documentation.** [https://awietek.github.io/xdiag/documentation/](https://awietek.github.io/xdiag/documentation/). **Role:** official usage reference for state, operator, eigenvalue, and evolution interfaces. **Limits:** official documentation describes XDiag generally; it does not certify this repository’s interoperability contract or parity results.
4. **Barker, M., et al. (2022), “Introducing the FAIR Principles for Research Software.”** _Scientific Data_ 9, 622. [DOI: 10.1038/s41597-022-01710-x](https://doi.org/10.1038/s41597-022-01710-x). **Role:** peer-reviewed background for making research software findable, accessible, interoperable, and reusable. **Limits:** the principles are a method framework, not evidence that every repository artifact has implemented or earned the FAIR properties.

Publication metadata and official documentation were checked through the issuing publisher or host. They provide independent method context only.

## Index

- **Adjacent lane / hardgate boundary:** [Exact adjacent/non-hardgate boundary](#7-the-exact-adjacentnon-hardgate-boundary)
- **VQE:** [KK-VQE](#kk-vqe)
- **Fermi–Hubbard:** [Three related lanes](#1-three-related-lanes)
- **Interoperability contract:** [Interoperability contract and parity fields](#3-interoperability-contract-and-parity-fields)
- **Routing:** [Routing and memory thresholds](#4-routing-and-memory-thresholds)
- **Parity:** [Interoperability contract and parity fields](#3-interoperability-contract-and-parity-fields)
- **Hardware / simulator:** [Step 5: Choose simulator or disclosed adapter](#step-5-choose-simulator-or-disclosed-adapter)
- **XDiag:** [XDiag interoperability](#xdiag-interoperability)
- **Tests and evidence:** [Tests and evidence boundaries](#6-tests-and-evidence-boundaries)
- **Reproducibility:** [Reproducibility pointers](#9-reproducibility-pointers)

## Editorial gate certifications

1. **Source-traceability gate — PASS.** Repository claims are linked to exact paths and source sections, and the source register distinguishes direct repository evidence from external method context.
2. **Epistemic-separation gate — PASS.** The paper separates classical simulation, mock/hardware adapters, VQE, exact diagonalization, XDiag interoperability, and physical confirmation.
3. **Scope-and-provenance gate — PASS.** The paper states mainline-only scope, names the 1,163-ref remote limitation, records the commissioned original-work provenance, and does not claim tests or hardware runs occurred.

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
