# Grounding Sources and Anchors

Every device track in `02-DEVICE-TRACKS/` and `03-COMPUTATIONAL-CHIPS/` must
cite specific files from this list (or an equally specific file not listed
here, added to this table when first cited) rather than gesturing vaguely at
"the theory." This file is the index of what actually exists in the repo to
anchor to, what each anchor actually claims, and what it does not claim.

## Formal core (highest scrutiny; treat as fixed background, not as a menu)

| File | What it actually establishes | What it does not establish |
|---|---|---|
| `proof/TIER_1_FORMAL.md` | The primary formal gate: 5D metric construction, executable checks, scope boundary. | Does not certify any hardware claim; hardware is entirely outside this gate's scope. |
| `STATUS.md` | The live pillar registry and current test receipts. Read the top entry for the actual current state before citing anything as "closed." | Registry labels are explicitly stated as "not proof of physical closure" (see the repository's own instruction file). |
| `FALLIBILITY.md` | The canonical list of open problems and non-claims. | N/A — this is the honesty backstop; if a hardware doc contradicts it, the hardware doc is wrong. |

## The (5, 7, 74) braid and compactification geometry

| File | What it actually establishes |
|---|---|
| `src/core/topological_hierarchy.py` | The winding-number/Chern-Simons-level construction within the formal 5D framework (`N_W = 5`, `K_CS = 74 = 5² + 7²`). This is a mathematical index over a compact extra dimension in a field-theoretic action — **not** a physical shape, wire, or circuit topology. |
| `src/core/manifold_curvature_fluctuations.py`, `src/core/twisted_torus_cmb.py` | Further formal uses of the torus/orbifold compactification in deriving CMB-sector predictions. Same caveat: "torus" here means S¹ (or S¹/Z₂) as a compact dimension in field theory, not a donut-shaped physical object. |
| `4-IMPLICATIONS/brain/TORUS_ARCHITECTURE.md` | **The repo's own worked example of how to do this kind of cross-domain mapping honestly.** It maps the (5,7,74) winding structure onto grid-cell neuroscience (Gardner et al., *Nature* 2022, DOI 10.1038/s41586-021-04268-7) and explicitly labels the mapping "speculative correspondences, not findings established by that paper." Any `AZ-HARDWARE/` document drawing a (5,7,74)-to-physical-device analogy should follow this exact pattern: cite the real external literature for the physical/biological fact, and separately and explicitly label the correspondence to the theory as speculative. |
| `.github/CONTEXT_SSCE.md` | The repo's own AI-evaluation protocol: formal core vs. adjacent tracks must stay separated, and adjacent tracks are not evidence for the formal core. This rule applies to `AZ-HARDWARE/` with no exception. |

## Quantum/computation adjacent tracks (closest existing bridge to real hardware)

| File / Product | What it actually establishes | TRL |
|---|---|---|
| `src/quantum/kk_vqe.py` | A hardware-efficient variational ansatz (Ry layers + CNOT ladder) built for a classical simulation of a small lattice model. | TRL 1–2 |
| `src/quantum/xdiag_bridge/` | A contract/parity bridge between this repo's own Fermi-Hubbard solver and XDiag (an independent, external exact-diagonalization package), used for internal cross-validation. | TRL 2 |
| `12-AZ-IP/31-az-braided-qubit-ansatz-studio/` (Product 31) | Exports `kk_vqe.py`'s ansatz as an explicit, JSON/OpenQASM 2.0 gate list for an 8-qubit braided-lattice instance; cross-validated against an independent from-scratch statevector simulator (max abs diff < 1e-9). Its own README states plainly: "Phase 1 (an actual cloud quantum-hardware run... ) and Phase 2... are not part of this product." | TRL 2–3 (simulation only; no cloud run performed) |
| `src/core/pillar250_quantum_materials_hardware_inverse_design_engine.py` (Pillar 250) | An **adjacent research track, explicitly non-hardgate**, per its own module docstring: "an engineering planning and comparative simulation surface... does not guarantee fabrication success or commercial device outcomes." Maps the (5,7,74) fingerprint onto device-readiness scoring heuristics (coherence margin, entangling fidelity, thermal isolation, fab repeatability, etc.). | TRL 1 (planning heuristics, not a validated model) |
| `7-OUTREACH/.../article-354-the-untouched-manifold-what-this-monorepo-could-still-become.md` | The repo's own candid roadmap essay. Explicitly proposes: Phase 0 (buildable now, simulation), Phase 1 (a real cloud quantum-hardware run, costed at "a few thousand dollars of compute"), Phase 2 (honest three-way comparison: classical solver vs. XDiag exact diagonalization vs. real noisy hardware). This is the most concrete, already-written bridge from this repo's software to a real TRL-4 hardware result, and `02-DEVICE-TRACKS/01-braided-qubit-coupling-testbed/` adopts it directly. | N/A (roadmap essay, not code) |
| `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` | §2–§3.1 (KK-mode-to-qubit mapping, circuit depth arithmetic) are a usable, verifiably correct TRL-1/2 anchor: a real circuit-depth calculation showing the existing 3-qubit VQE fits current superconducting coherence times. §3.3/§4 assert a Majorana topological-qubit fusion category shares "the same Chern-Simons theory" as this repo's KK braiding, and that running the classical-simulated VQE and reading an energy splitting is "hardware-in-the-loop verification of the LiteBIRD prediction before 2032" — **this is not established by any experiment in this document or elsewhere in the repo**; a lab qubit's internal energy gap and a CMB birefringence angle are unrelated physical systems and energy scales. Unlike Pillar 250 or Product 31's README, this file carries no explicit non-hardgate/adjacent-track boundary statement. `03-COMPUTATIONAL-CHIPS/` uses §2–§3.1 only and does not extend §3.3/§4. | TRL 1–2 (§2–3.1 only); §3.3/4 unverified |
| `12-AZ-IP/43-az-geometric-tori-transformer/` (Product 43) | A real, from-scratch NumPy transformer whose positional encoding is built from the repo's own integer `Z_74` lattice / (5,7) braid winding / 12/37 tick cadence, wired into PsiCat Navigator as a native tool. Its own README states "TRL-1 (user-corpus workflow implemented; no real-corpus quality benchmark)." This is a software positional-encoding scheme — not a hardware claim, and not evidence that any physical device embodies a "Z_74 toroidal phase lattice." | TRL 1 (per its own README) |
| `12-AZ-IP/44-axiomzero-weave/` (Product 44) | A real orchestration layer connecting Products 16, 43, PsiCat's control plane, memory, and Pentad governance into a seven-stage (`perceive→ground→recall→reason→challenge→reconcile→record`) pipeline with a bounded 5-worker/32-node scheduler and explicit producer/consumer dependencies. Its own first line: "adjacent software integration, not a physics claim." This defines a real, already-existing workload graph usable as the traffic pattern for a torus-vs-mesh NoC simulation (see `grounded-concept-and-near-term-path.md` Step 1) — it is not itself a hardware design. | Software only (per its own README) |

## Materials, optics, and calorimetry adjacent tracks

| File / Product | What it actually establishes | TRL |
|---|---|---|
| `12-AZ-IP/28-az-calorimetry-console/` (Product 28) | A software console for modeling/logging calorimetry data against the cold-fusion/LENR falsifier protocol. | Software only |
| `12-AZ-IP/29-az-polariton-vortex-analyzer/` (Product 29) | A software analyzer for polariton vortex signatures (condensed-matter/photonics adjacent track). | Software only |
| `12-AZ-IP/30-az-materials-screening-engine/` (Product 30) | A software screening engine for candidate materials against the repo's braided-geometry heuristics. | Software only |
| `src/cold_fusion/` (Pillar 15) | **Explicitly framed as a falsifiable COP (coefficient of performance) prediction, not a confirmation that LENR occurs.** Any physical calorimetry rig built against this must preserve that framing exactly; it is not license to claim "cold fusion works." | N/A (prediction + falsifier framework) |
| `8-SAFETY/SAFETY/RADIOLOGICAL_SAFETY.md`, `8-SAFETY/SAFETY/admissibility_checker.py`, `8-SAFETY/SAFETY/thermal_runaway_mitigation.py` | The repo's existing radiological-risk analysis and admissible-parameter/thermal-runaway tooling for the cold-fusion falsifier. Any physical calorimetry rig must run its proposed parameters through `admissibility_checker.py`'s logic (or a bench equivalent) before any real electrolysis cell is powered. | N/A (safety tooling) |

## Cosmology/birefringence (hardest to bring to a benchtop)

| File | What it actually establishes |
|---|---|
| `docs/` birefringence prediction entries (see `STATUS.md`'s falsification section) | β ∈ {≈0.273°, ≈0.331°} canonical / {≈0.290°, ≈0.351°} derived; falsifiable primarily by LiteBIRD (~2032), a satellite mission, not a benchtop instrument. | 
| **Implication for hardware** | AxiomZero cannot build a CMB polarimeter that competes with LiteBIRD. The honest hardware-adjacent contribution here is instrumentation literacy and a partnership/monitoring path, not a competing physical build — see `02-DEVICE-TRACKS/04-cmb-birefringence-precursor-and-partnership-path/README.md`. |

## Neuroscience/consciousness (cited for the torus-analogy method, not for a device)

| File | Use |
|---|---|
| `src/consciousness/coupled_attractor.py`, `5-GOVERNANCE/Unitary Pentad/pentad_scenarios.py` | Existing coupled-oscillator/attractor-dynamics code in this repo. Cited in `03-COMPUTATIONAL-CHIPS/` only as prior art for "this repo already has coupled-oscillator attractor models in software," not as evidence that any physical oscillator network reproduces consciousness, cognition, or any hardgate physics claim. |

## Maintaining this table

When a device track cites a repo file not yet listed here, add a row before
merging. This keeps "anchor to the repo" an actual, checkable property of
this folder rather than a slogan.
