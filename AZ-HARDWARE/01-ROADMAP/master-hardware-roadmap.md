# Master Hardware Roadmap

**Status:** TRL 0–2 planning document. No budget has been committed; no
procurement has occurred.

This roadmap sequences `AZ-HARDWARE/`'s five device tracks and the
computational-chips track by **cost and evidence dependency**, not by
excitement. Cheaper, more certain steps come first. A later phase is not
started until the phase it depends on has produced a real, written result
(positive or negative) — a negative or null result is not failure, it is
data, and this roadmap uses it the same way `STATUS.md` treats a failed
falsification check: as required information, recorded, not hidden.

## Phase 0 — Software-only (TRL 1→2), $0 marginal cost

Everything already simulatable in existing repo code, run to completion and
written up honestly before any physical spend:

1. Run `12-AZ-IP/31-az-braided-qubit-ansatz-studio`'s existing cross-
   validation suite and confirm current pass status.
2. Execute the "Phase 0" step already described in
   `7-OUTREACH/.../article-354-...md` and `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md`
   §6 (classical VQE simulation) if not already current.
3. Torus-vs-mesh NoC simulation for Product 44's real workload graph (see
   `03-COMPUTATIONAL-CHIPS/grounded-concept-and-near-term-path.md` Step 1).
4. Literature-survey pass (this roadmap's `04-EXISTING-TECH-SURVEY/` files)
   completed and cited before any device track proceeds past its own
   planning stage.

## Phase 1 — Cloud/remote instrumentation (TRL 2→3), low cost (credits/fees only)

1. Run the existing VQE ansatz (Product 31 export) on a real cloud QPU
   (IBM Quantum free tier first; paid trapped-ion backends only if the
   free-tier result justifies the spend).
2. `02-DEVICE-TRACKS/04-cmb-birefringence-precursor-and-partnership-path/`:
   monitoring/partnership-only — no benchtop build (LiteBIRD is a satellite
   mission; see that track's README for why a competing benchtop instrument
   is not proposed).

## Phase 2 — Small benchtop rigs (TRL 3), hundreds to low thousands of dollars

Gated on Phase 0/1 producing a written result and a safety review against
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`:

1. `02-DEVICE-TRACKS/03-calorimetry-cold-fusion-falsifier-rig/` — the
   cheapest, most mature physical track, directly extending Product 28's
   existing software console and the repo's own COP-falsifier framing.
2. `02-DEVICE-TRACKS/05-braided-lattice-materials-screening-bench/` — small-
   sample materials characterization extending Product 30.

## Phase 3 — Specialized optics/photonics benches (TRL 3→4), low-to-mid thousands, likely requires shared facility time

1. `02-DEVICE-TRACKS/02-polariton-photonic-vortex-testbed/` — extends
   Product 29; requires either a university optics-lab partnership or a
   significant personal optics-bench investment; not started until Phase 0
   software validation and an explicit facility-access plan exist.
2. `02-DEVICE-TRACKS/01-braided-qubit-coupling-testbed/` — the real-hardware
   coupling-device track beyond a cloud QPU run (any physical qubit
   coupling element); gated behind Phase 1's cloud-QPU result and,
   realistically, behind an actual institutional partnership, since this is
   the one track closest to genuinely novel physical fabrication.

## Phase 4 — Computational-chips literature-only survey (ongoing, TRL 1)

Per `03-COMPUTATIONAL-CHIPS/grounded-concept-and-near-term-path.md`: kept at
literature-survey and software-simulation status indefinitely unless and
until a real fabrication partner is engaged. No phase gate pushes this past
TRL 1-2 on its own schedule; it is explicitly decoupled from the Phase
0–3 physical-device roadmap above, since it depends on exotic fabrication
access (cleanroom nanolithography, ultrafast lasers) this program does not
currently have a path to.

## What this roadmap deliberately does not contain

A fixed calendar, a committed total budget, or a named funding source. Per
`00-FOUNDATIONS/epistemic-status-and-trl-ladder.md` rule 3, no cost is stated
here that was not independently checked (see `existing-tech-to-modify.md`
and each device track's own README for the costs that were checked).
