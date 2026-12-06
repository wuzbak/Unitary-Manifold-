# Grounded Concept and Near-Term Path

This is the "truth path" extracted from both chip inputs: what is real,
what is buildable now at ~$0 marginal cost, and what stays as cited
literature-only interest rather than a build target.

## Real technology classes confirmed in this pass (external citations)

These were verified by direct web lookup during this session, not assumed
from the chip inputs. They are TRL 1 anchors (real, cited, published; not
yet applied to anything in this repository):

- **Nanoscale vacuum-channel transistors are real and already demonstrated.**
  J.-W. Han, M.-L. Seol, D.-I. Moon, G. W. Hunter, M. Meyyappan et al.
  (NASA Ames Research Center / NASA Glenn Research Center), "Nanoscale
  Vacuum Channel Transistor," *Nano Letters*, 2017 (also fabricated on
  150 mm silicon-carbide wafers in follow-up work). The device: a surround-
  gate structure with sub-50 nm source–drain vacuum channel, 10 nm
  source-to-gate distance, operating below 5 V with drive current above
  3 microamperes, explicitly pitched as a possible post-Moore's-Law
  alternative to semiconductor transistors. **This single real paper
  independently confirms the "sub-50 nm vacuum gap, low-voltage ballistic
  ok transport" premise both chip inputs assumed — but as an existing,
  already-published, already-characterized device, not as something either
  input derived or needs to re-derive from scratch.**
- **Tantala (Ta₂O₅) integrated photonics is a real, active research field.**
  Recent work demonstrates ultralow-loss Ta₂O₅ microresonators (titania-
  tantala claddings) for soliton microcomb generation, with measured
  thermo-optic coefficient on the order of 1×10⁻⁵ K⁻¹ — the correct order of
  magnitude region the chip inputs were gesturing at (their specific number,
  +2.3×10⁻⁵ K⁻¹, was not independently verified and should not be reused
  without its own citation). Monolithic 3D integration of tantala photonics
  onto other photonic platforms has also been demonstrated. Tantala is
  separately well known as the high-index layer in LIGO-grade low-loss
  mirror coatings.
- **TaOx resistive-switching memory (memristors) is a real, published
  materials-science field**, including recent demonstrations of
  non-filamentary switching with multi-hour measured retention at 190 °C
  projected to roughly 10-year retention at 85 °C, and broader work on the
  thermal/electrical transport mechanisms governing oxide-memristor
  reliability.
- **Torus and mesh network-on-chip / HPC interconnect topologies are
  mainstream, decades-old, real engineering** (e.g. IBM Blue Gene/L's 3D
  torus interconnect, Cray Gemini). This is the one place a literal
  "torus" shape is legitimately about network topology rather than physical
  geometry, and it is unrelated to the Unitary Manifold's compact dimension
  (see Pattern 1 in `what-doesnt-work-and-why.md`) — it can be used on its
  own merits as an interconnect design choice.
- **5D femtosecond-laser optical data storage in fused silica is real**,
  related to the University of Southampton's "5D memory crystal" research
  and to Microsoft's real Project Silica program. This is a data-storage
  technology, not a compute substrate; nothing in this repository currently
  needs glass-based archival storage, but it is a legitimate thing to
  watch.
- **The five named FPGA boards are real, currently-shipping commercial
  products** (AMD Kria KV260, PYNQ-Z2, Terasic DE2-series/Agilex boards,
  Lattice ECP5 eval boards, Alchitry Cu). Heterogeneous FPGA clusters
  linked over Ethernet/SPI are a real, buildable hobbyist/research pattern.
  Nothing about combining them requires, proves, or tests the Unitary
  Manifold's physics; they are general-purpose reconfigurable logic.

## What this repository already has, accurately described

- `src/quantum/kk_vqe.py` + `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §2–3.1:
  a real, working, classically-simulated 3-qubit VQE whose circuit depth
  (9 Ry + 4 CNOT gates, ≈1.25 µs at typical superconducting gate times) is
  well within reach of a real cloud QPU run today. This is TRL-2
  (concept + circuit designed, not yet executed on real hardware per the
  document's own roadmap table, which lists "PennyLane/Qiskit hardware
  translation" and "IBM Quantum 3-qubit hardware run" as **Planned**, not
  done).
- `12-AZ-IP/31-az-braided-qubit-ansatz-studio`: the actual existing bridge
  from this repository's braid structure to a real cloud quantum backend
  export, already TRL-labeled (TRL-2) in its own README.
- `12-AZ-IP/43-az-geometric-tori-transformer`: a real, from-scratch, NumPy
  transformer using the Z₇₄ integer lattice as a *positional encoding
  scheme inside a software model* — TRL-1 per its own README ("user-corpus
  workflow implemented; no real-corpus quality benchmark"). This is
  software architecture, not a hardware claim, and its own documentation
  does not claim otherwise.
- `12-AZ-IP/44-axiomzero-weave`: an orchestration layer connecting the
  above products plus governance and memory; explicitly labeled "adjacent
  software integration, not a physics claim" in its own first line.

None of these three products claim to be, or need to become, physical
hardware. They are legitimate software artifacts that a hardware program
could eventually *target* (e.g., run an existing ansatz on a real QPU),
which is a fundamentally smaller, cheaper, and more honest step than
building a novel toroidal optical-vacuum device from scratch.

## The actual near-term path (cheapest first, TRL-staged)

### Step 1 (TRL 1→2, $0, software only): Torus-vs-mesh NoC simulation

If the real interest is "does a torus-shaped interconnect help," this is
directly testable in software, this week, for free: write a discrete-event
or cycle-accurate simulation (e.g. using an open-source NoC simulator such
as Booksim2, or a from-scratch Python model consistent with this
repository's existing simulation conventions) comparing a torus topology
against a mesh/tree baseline for the actual traffic pattern Product 44's
orchestration graph produces (its own README describes a bounded 5-worker,
32-node scheduler with explicit producer/consumer dependencies — a real,
already-defined workload to simulate against, rather than an invented one).
This is the one place in both inputs where "torus" can be used honestly: as
a real interconnect topology choice, benchmarked against alternatives, for
a real existing workload.

### Step 2 (TRL 2→3, $0, cloud quantum credits only): Run the existing VQE on real hardware

Execute the existing `kk_vqe.py` 3-qubit circuit (or its Product-31 ansatz
export) on a real cloud superconducting or trapped-ion backend (IBM Quantum
has a free tier; IonQ/Quantinuum typically require paid credits). This
directly completes the "Planned" roadmap item already written into
`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §6, with no new hardware purchase.
Report the real measured result (including if it disagrees with the
simulated expectation) rather than treating a successful run as any kind of
cosmological verification — per the boundary stated in this folder's
`README.md`, a lab qubit result does not verify a LiteBIRD-scale prediction.

### Step 3 (TRL 1, $0, literature-only): A real external-partnership literature survey

Produce one internal document — not an outreach letter, not addressed to
any company — that accurately summarizes the real state of the art in
vacuum nanoelectronics, tantala photonics, and TaOx memristors (using the
citations above as a starting point, each individually re-verified before
any external use), explicitly as background research AxiomZero could
someday discuss with an actual fabrication partner or research group. No
claim of alignment with any specific company's roadmap (Microsoft's or
anyone else's) is made without that company's own published materials
being read and cited directly.

### Deferred / not recommended at this time

- Any literal physical ceramic/tantalum/vacuum-tube build ("Holon-0"),
  laser-triggered toroidal resonator fabrication, or FPGA-ring hardware
  purchase. These are TRL 0–1 ideas with no simulated or literature-
  verified design behind the specific numbers proposed. If AxiomZero wants
  to pursue the 5-board FPGA cluster idea specifically as a **general-
  purpose heterogeneous compute testbed** (dropping the Z₇₄-lattice
  framing entirely and keeping only "useful hobbyist cluster, maybe reuses
  Step 1's NoC-topology result"), that is a legitimate, independently
  justifiable ~$1,350 hobby-electronics purchase — but it should be scoped,
  costed, and justified on that basis alone, not as validation of this
  repository's physics.
- Sending the drafted Microsoft Research proposal, in this or materially
  similar form, to Microsoft or anyone else.
- Committing to any of the $35k–$450k+ prototype budget figures as a real
  funding ask.

## Systems Engineering Summary (Steps 1–2 only)

Per `00-FOUNDATIONS/systems-engineering-standards.md`. Step 3 (literature
survey) and the deferred items remain TRL 0–1 narrative; no requirements
table is imposed on pure literature review.

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| CHIP-R1 | NoC simulator models Product 44's actual producer/consumer graph, not an invented workload | Keeps the simulation honest about what it tests | Inspection (graph extracted from Product 44 source, not hand-written) |
| CHIP-R2 | Torus-vs-mesh comparison reports both topologies' results, including if mesh wins | Prevents a foregone conclusion | Analysis |
| CHIP-R3 | Existing VQE cloud run (Step 2) reuses Product 31's export unmodified | Tests the real artifact, not a new one | Demonstration |

**Interfaces**

- Software: Product 44 scheduler graph → NoC simulator input format
  (`[INTERFACE TBD]` until the simulator is written).
- Software: Product 31 export → cloud QPU provider API (same interface as
  Track 01's TRK-01 entry).

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| CHIP-RISK1 | NoC simulation shows no meaningful difference between topologies | M | L | A null result is a valid, reportable outcome — not a reason to keep tuning until torus "wins" |
| CHIP-RISK2 | Literature survey (Step 3) drifts back toward unearned institutional-alignment language | L | H | Every draft reviewed against `what-doesnt-work-and-why.md` Pattern 4 before any external use |

## One follow-up recommendation outside this folder's scope

`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` would benefit from the same
explicit "non-hardgate / adjacent track" epistemic-boundary statement that
`src/core/pillar250_...py` and `12-AZ-IP/31-.../README.md` already carry,
specifically bounding §3.3/§4's cosmological-verification claims. This is
noted here for Thomas's awareness; it was not edited as part of this pass,
since it sits outside `AZ-HARDWARE/` and was not part of the requested
scope.
