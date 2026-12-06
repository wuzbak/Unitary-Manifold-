# Device Track 01 — Braided-Qubit Coupling Testbed

**Status:** TRL 1–2. Software bridge exists and is tested; no physical qubit
hardware has been built, purchased, or run against this track.

## What this track is

The physical-hardware extension of `12-AZ-IP/31-az-braided-qubit-ansatz-
studio` and `src/quantum/kk_vqe.py`: taking the already-exported,
already-cross-validated 8-qubit braided-lattice ansatz and actually running
it on real quantum hardware, then — only if that result justifies it —
exploring whether a coupling element designed specifically around the
(5,7) braid structure would behave differently from a generic ansatz on
the same hardware.

## Near-term step (Phase 1 of the roadmap, no new hardware)

Run the existing Product 31 ansatz export on a real cloud QPU (IBM Quantum
free tier first). Report the measured result honestly, including if it
disagrees with the classical-simulated expectation. This single step
completes an item `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §6 already lists
as "Planned."

## What this track is explicitly not claiming

- Not a claim that any dedicated physical hardware exists or is being
  built today.
- Not a claim that a cloud-QPU run of this ansatz would verify, falsify, or
  say anything about the LiteBIRD birefringence prediction (see
  `03-COMPUTATIONAL-CHIPS/README.md`'s note on
  `docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §3.3/§4 for why that inferential
  leap is not supported).
- Not a claim that AxiomZero currently has cryostat, dilution-refrigerator,
  or qubit-fabrication access of any kind.

## Dependencies and gates

- Depends on Phase 0 (software validation) being current.
- Any move past a cloud-QPU run requires an actual institutional
  partnership (see `01-ROADMAP/bridges-to-next-gen-hardware.md` Bridge 1).
  This track does not propose building qubit hardware independently.

## Safety

No physical-safety concerns at the cloud-QPU-run stage (no lab hazards).
If this track ever proceeds to a physical coupling element, it must link
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md` before any
procurement, given that cryogenic/quantum-computing hardware is a
dual-use/export-control-aware category.
