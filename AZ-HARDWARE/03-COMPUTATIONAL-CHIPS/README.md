# 03 — Computational Chips: Method and Status

**Folder:** `AZ-HARDWARE/03-COMPUTATIONAL-CHIPS/`
**Status:** TRL 0–1 extraction and grounding pass complete. No fabrication,
no simulation of the proposed device, no external outreach has occurred.

## Why this folder exists

Thomas supplied two dense, informal idea inputs for a "computational chip"
built on this repository's physics. He explicitly asked that the fantasy be
removed, the effort grounded, the false separated from the true, and the
underlying **intent** be extracted over the granular (often numerically
precise but ungrounded) detail. This folder is the record of that extraction.

## What was supplied (summary, not reproduction)

- **Input 1 — "Holon-0":** a DIY/kitchen-buildable concept — a ceramic torus
  substrate with embedded tantalum foil traces, 5 and 7 small vacuum tubes
  wired as two coupled oscillator rings, cross-coupled through "74"
  tantalum-oxide capacitive/memristive nodes — framed as a physical
  instantiation of the repository's radion field φ and irreversibility field
  B_μ.
- **Input 2 — escalated AI-generated "research":** a "Tantalum–Alumina–
  Vacuum–Laser Toroidal Co-Processor" with invented coupled-simulation
  numbers, three "engineering fixes," a cost/feasibility breakdown
  ($35k–$450k+), a fully drafted outreach letter to Microsoft Research/
  Microsoft Quantum, a 5-board heterogeneous FPGA "toroidal ring" build plan,
  and further material on TaOx memristors, vacuum-channel transistors, 5D
  optical crystal memory, and torus-topology interconnects.

## Method applied

Each input was processed against the TRL ladder and claim-class system in
`00-FOUNDATIONS/epistemic-status-and-trl-ladder.md`:

1. **Identify the real, independently-citable technology classes** embedded
   in the input (tantala photonics, TaOx memristors, nanoscale vacuum-channel
   transistors, torus/mesh network-on-chip topology, 5D optical glass
   storage, commercial FPGA boards). These are real fields with real
   literature — verified in this pass (see citations below) — independent of
   whether the input's specific numbers or framing around them are accurate.
2. **Identify the confabulation patterns** that recur across both inputs and
   explain structurally why each one fails, rather than only listing
   individual wrong facts. See `what-doesnt-work-and-why.md`.
3. **Verify what the repository itself already contains** before trusting the
   input's description of it. The input cited `src/quantum/kk_vqe.py`,
   `12-AZ-IP/43-az-geometric-tori-transformer`, `12-AZ-IP/44-axiomzero-weave`,
   and `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md`. All four exist. Their actual
   content — not the input's paraphrase of it — is what `grounded-concept-
   and-near-term-path.md` builds on. One existing document
   (`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md`) is flagged below as itself
   carrying claims past what is established; this folder does not inherit
   those claims uncritically.
4. **Extract intent, propose a TRL-staged path that starts at TRL 0–1 and
   spends nothing**, before any version of this ever reaches a cleanroom,
   vendor quote, or outside institution. See `grounded-concept-and-near-term-
   path.md`.

## A note on `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md`

This file is real, already in the repository, and was read in full as part
of this grounding pass. It is a legitimate, well-organized mapping of the
(5,7,74) braid structure onto qubit gates and makes a verifiably correct
near-term claim (§3.1: a 3-qubit, 2-layer VQE circuit fits easily within
current superconducting coherence times — this is a straightforward circuit-
depth arithmetic check, not a contested claim).

It also contains claims this folder does **not** extend or rely on without
flagging them first:

- §3.3/§4 assert that a Majorana zero-mode fusion category is "the same
  Chern-Simons theory" as this repository's KK braiding mechanism, and that
  running the existing classical-simulated VQE on a lab qubit and reading an
  energy splitting constitutes "hardware-in-the-loop verification of the
  LiteBIRD prediction before 2032." A toy 3-qubit model's internal energy
  gap and a cosmological birefringence angle measured in the CMB are
  different physical systems at different energy scales; no experiment
  described in that document, or anywhere else found in this repository,
  establishes a measured causal or even correlational link between the two.
  Sharing an integer label (74) is not evidence of shared physics.
- Unlike `src/core/pillar250_...py` or `12-AZ-IP/31-.../README.md`, this
  document does not carry an explicit "non-hardgate / adjacent track"
  epistemic-boundary statement at its top.

This folder treats `TOPOLOGICAL_HARDWARE_ALIGNMENT.md`'s circuit-depth and
gate-mapping content (§2–§3.1) as a usable TRL-1/2 anchor, and treats its
§3.3/§4 cosmological-verification claims as themselves unverified and out of
scope — not as a stepping stone to the user's chip-idea inputs, which is how
the second input used them. A recommendation to add an epistemic-boundary
header to that file is noted in `grounded-concept-and-near-term-path.md` as
a follow-up outside this folder's own scope.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method and status |
| `what-doesnt-work-and-why.md` | Confabulation patterns catalogued with examples |
| `grounded-concept-and-near-term-path.md` | The real, buildable, zero/low-cost path forward |
| `schematic-and-block-diagram.md` | Honest block diagrams, TRL-labeled |

No claim in this folder should be read, quoted, or forwarded externally
(including to any vendor, university, or company) without re-checking it
against `00-FOUNDATIONS/epistemic-status-and-trl-ladder.md` first.
