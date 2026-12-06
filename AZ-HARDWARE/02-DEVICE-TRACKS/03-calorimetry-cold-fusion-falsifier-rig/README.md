# Device Track 03 — Calorimetry / Cold-Fusion COP Falsifier Rig

**Status:** TRL 1–2 planning. No electrolysis cell has been built or
powered. This is the cheapest and most mature physical track in
`AZ-HARDWARE/` and the best near-term candidate for an actual physical
build.

## What this track is

The physical-hardware extension of `12-AZ-IP/28-az-calorimetry-console`
(Product 28) and `src/cold_fusion/` (Pillar 15). Pillar 15 is **explicitly
framed as a falsifiable COP (coefficient-of-performance) prediction, not a
confirmation that LENR occurs** — this track must preserve that framing
exactly. The goal of a physical rig is to produce a real, honestly reported
calorimetry result (null or positive) against that falsifier, not to
confirm a predetermined outcome.

## Near-term step

A standard Pd/D (and Pd/H control) electrolysis cell with calibrated
calorimetry (Seebeck or isoperibolic), run with the existing Product 28
console for data logging, with every proposed parameter (voltage, current,
cell geometry, electrolyte concentration) run through
`8-SAFETY/SAFETY/admissibility_checker.py`'s logic before the cell is
powered.

## What this track is explicitly not claiming

- Not a claim that cold fusion/LENR has occurred, occurs reliably, or is
  confirmed by this repository's theory. A real build that measures zero
  excess heat is a successful, reportable, and expected-possible outcome,
  not a failure of this track.

## Dependencies and gates

Depends on Product 28's console being current, and on a completed safety
review (next section) before any cell is powered.

## Safety

High-voltage (electrolysis power supply), hydrogen/deuterium gas evolution
(flammability, ventilation), and standard Pd-electrode handling hazards all
apply. This track must link and follow
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md` and
`8-SAFETY/SAFETY/RADIOLOGICAL_SAFETY.md` / `thermal_runaway_mitigation.py`
before any cell is powered — no exception.
