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

## Systems Engineering Summary

Per `00-FOUNDATIONS/systems-engineering-standards.md`. This is the most
mature physical track in the folder and the first one expected to reach
TRL 3 (actual bench-tested result).

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| TRK-03-R1 | Every proposed cell parameter set (voltage, current, electrolyte, geometry) passes `8-SAFETY/SAFETY/admissibility_checker.py` before the cell is powered | Hard safety gate, non-negotiable | Inspection (checker output attached to run log) |
| TRK-03-R2 | Pd/D cell and Pd/H control cell are run under matched conditions in the same measurement campaign | Prevents an uncontrolled comparison | Test (logged run pair) |
| TRK-03-R3 | Calorimeter calibration (heater-input-vs-measured-output) is performed and its uncertainty stated before any excess-heat claim is made | A COP claim without a stated calorimeter uncertainty is not falsifiable | Test (calibration curve + residual) |
| TRK-03-R4 | Result (null or positive) is reported in full, including a negative/null result | Preserves the falsifier framing in `src/cold_fusion/` | Inspection (report review before publication) |

**Interfaces**

- Electrical: regulated DC power supply → electrolysis cell electrodes
  (voltage/current range `[INTERFACE TBD]` until a specific cell geometry
  is fixed and cleared by the admissibility checker).
- Thermal/data: calorimeter sensor output → Product 28 console logging
  input.
- Gas handling: cell headspace → ventilation (see risk register).

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| TRK-03-RISK1 | H₂/D₂ gas accumulation in an unventilated enclosure | M | H | Mandatory ventilation, gas sensor, checklist before power-on, per `8-SAFETY/SAFETY/thermal_runaway_mitigation.py` conventions |
| TRK-03-RISK2 | Calorimeter calibration drift over a long run | M | M | Re-calibrate before and after each measurement campaign, not just once at setup |
| TRK-03-RISK3 | Pd electrode cost/lead time | L | L | Source from standard chemical/electrode suppliers; no exotic material required |

## Safety

High-voltage (electrolysis power supply), hydrogen/deuterium gas evolution
(flammability, ventilation), and standard Pd-electrode handling hazards all
apply. This track must link and follow
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md` and
`8-SAFETY/SAFETY/RADIOLOGICAL_SAFETY.md` / `thermal_runaway_mitigation.py`
before any cell is powered — no exception.
