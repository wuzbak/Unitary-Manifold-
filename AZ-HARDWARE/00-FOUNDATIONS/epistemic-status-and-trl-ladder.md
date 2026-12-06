# Epistemic Status and TRL Ladder

This document is the single rule every other file in `AZ-HARDWARE/` is held
to. If a claim in this folder is not labeled against this ladder, that is a
defect in the document, not a license to assume the highest confidence
level.

## Why a TRL ladder (not just "theoretical vs. real")

Standard engineering practice (originating at NASA, now widely used across
aerospace, defense, and deep-tech venture engineering) uses a nine-level
Technology Readiness Level scale precisely because "theoretical" and "real"
collapse too much useful distinction. A circuit simulated in SPICE and a
circuit that has survived a thermal-cycling test are both "not yet a
product," but they are not the same claim. We adopt the same scale `12-AZ-IP`
products already use informally (see Product 31's "TRL-2" label) and make it
explicit and mandatory here.

| TRL | Definition (adapted for this program) | Example in this folder |
|---|---|---|
| **TRL 0** | Idea / numerological or structural inspiration only. No simulation, no physics check, no engineering spec. | A naming choice like "5 inner-ring elements, 7 outer-ring elements" with no stated engineering reason beyond matching the (5,7) braid. |
| **TRL 1** | Basic principles observed and reported; grounded in cited, real physics/engineering literature, but not yet applied to this program's specific design. | "Ta₂O₅ has relative permittivity ≈ 25–27" (real, citable materials science) cited as a property this program could use. |
| **TRL 2** | Concept and/or application formulated; a specific design exists on paper or as a block diagram; feasibility reasoning is explicit, but nothing has been simulated end-to-end. | A block diagram for a device track with a stated operating principle and open risks list. |
| **TRL 3** | Analytical and/or experimental proof-of-concept; the design (or its core sub-circuit) has been simulated (SPICE, Python/NumPy, statevector simulator) or bench-tested in isolation. | Product 31's braided-qubit ansatz: simulated and cross-validated against an independent statevector simulator, never run on real quantum hardware. |
| **TRL 4** | Component and/or breadboard validation in a lab environment; a real, informal prototype exists and has been measured, even if crude. | Not yet reached by anything in this folder. |
| **TRL 5** | Component and/or breadboard validation in a relevant environment (closer to real operating conditions). | Not yet reached. |
| **TRL 6** | System/subsystem model or prototype demonstrated in a relevant environment. | Not yet reached. |
| **TRL 7** | System prototype demonstrated in an operational environment. | Not yet reached. |
| **TRL 8** | Actual system completed and qualified through test and demonstration. | Not yet reached. |
| **TRL 9** | Actual system proven through successful mission/production operations. | Not yet reached. |

**Current ceiling for this entire folder: TRL 2–3**, and only for the
specific sub-items that cite an existing simulated/tested `12-AZ-IP` product.
Everything else defaults to TRL 0–1 until stated otherwise with a citation.

## The three claim classes (use these labels explicitly in every device doc)

1. **Cited real engineering/physics** — a fact about the world that is true
   independent of the Unitary Manifold (e.g. tantalum's native oxide forms
   instantly in air; FPGAs are field-reconfigurable; a Pd/D electrolysis cell
   can be run safely at household-accessible voltages with correct
   containment). These need a real citation or a widely-known-fact flag, not
   a repo pillar reference.
2. **Direct engineering use of an existing repo module** — e.g. "export
   `kk_vqe.py`'s ansatz via Product 31 and submit it to IBM Quantum's public
   queue." This is TRL-2/3 already (simulated), and the *next* step (a real
   cloud run) is a concrete, costed TRL-3→4 step, not speculation.
3. **Structural/naming analogy to Unitary Manifold theory** — e.g. "size this
   coupling network using 5 and 7 elements because those are the braid's
   winding numbers." This is always TRL 0 unless and until an engineering
   reason independent of the analogy is also given (for example: 5 and 7
   being coprime is a real, useful property for avoiding frequency
   lock-in in a coupled-oscillator network — that part is claim class 1 and
   can be cited on its own merits; the specific choice of *these* two
   integers *because* they appear in the theory remains claim class 3).
   Class 3 claims must never be written as if they were class 1 or 2.

## The "intent over granularity" rule

When a hardware idea is rough, numerologically overloaded, or mixes classes
1–3 without labeling them (this happens; see
`03-COMPUTATIONAL-CHIPS/what-doesnt-work-and-why.md` for a worked example),
the job of any document in this folder is to:

1. Extract the underlying **engineering intent** (what problem is this
   trying to solve, what capability is it trying to create).
2. Re-express that intent using only claim classes 1 and 2 wherever
   possible.
3. Keep any class-3 analogy that survives, but label it as inspiration, not
   justification.
4. State plainly which parts of the original idea do not survive this
   process and why (the "what doesn't work" sections across this folder
   exist for exactly this purpose, and they are not optional).

## Falsification discipline carries over from the physics core

Per `3-FALSIFICATION/` and the repo's standing falsification culture: every
device track must state what result would show the design does **not** work
as planned, not only what would show it does. A device track with no stated
failure condition is incomplete.

## Also read

- `grounding-sources-and-anchors.md` — exactly which repo files each device
  track is allowed to cite, and what each one actually says.
- `safety-dual-use-and-export-awareness.md` — non-negotiable for any device
  track with a physical hazard class.
