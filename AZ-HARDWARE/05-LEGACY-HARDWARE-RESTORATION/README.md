# 05 — Legacy Hardware Restoration and Adaptation

**Status:** TRL 1–3 mixed (see each use case; restoration/calibration of a
real existing instrument is often TRL 3 immediately, since the instrument
already exists and only needs repair and recalibration — this is the one
corner of `AZ-HARDWARE/` where "already real" is the common case, not the
exception).

## Why this folder exists

AxiomZero was asked to treat restoration and adaptation of old
hardware — analog-era test gear, 1980s–90s computing and lab equipment, and
otherwise-forgotten instruments — as a full, expert-attention program
living alongside the next-generation hardware tracks in `02-DEVICE-TRACKS/`
and `03-COMPUTATIONAL-CHIPS/`, not as a nostalgia side-project. The premise
is explicit and grounded (see `04-sustainability-case-and-metrics.md` for
citations): a large and growing share of real engineering value — in
measurement accuracy, repairability, resilience, and avoided embodied
carbon — already exists in hardware that was manufactured decades ago and
is being discarded faster than it is being reused. Restoring and adapting
it is real, legitimate, present-tense systems engineering, not a
metaphor for anything in the Unitary Manifold's physics.

## What this folder is not

- Not a claim that any piece of vintage hardware embodies, proves, or is
  "aligned with" this repository's (5,7,74) braid structure or any other
  physics claim. A 1970s function generator is a function generator. Its
  value here is exactly its real, mundane, well-characterized measurement
  capability — nothing more is claimed.
- Not a claim that restoration replaces the modern instrumentation needed
  for the device tracks in `02-DEVICE-TRACKS/`. Restored gear is proposed
  as a **cost-effective, sustainability-motivated supplement** — cheap
  signal sources, scopes, and controllers for benches that do not need
  state-of-the-art specifications — not as a substitute where modern specs
  are actually required (e.g. the calorimetry track's precision thermal
  measurement still needs a calibrated modern or professionally
  recalibrated instrument where the falsifier's uncertainty budget demands
  it).

## Method

Every entry in this folder states, for each piece of hardware or hardware
class:

1. **What era and class it is** (analog test gear; 80s/90s digital
   computing/lab automation; "forgotten" — meaning still excellent but no
   longer commercially supported — scientific instruments).
2. **What specifically needs restoring** (recapping, recalibration,
   interface adaptation, firmware/software emulation) and the known,
   named hazards of doing so (see
   `05-safety-and-recapping-protocols.md` — this is mandatory before any
   physical work, not optional reading).
3. **A specific, named use case inside AxiomZero's actual work** — which
   `02-DEVICE-TRACKS/` track, which `AOS/` production need, or which
   general lab-operations need it serves — not a generic "this would be
   useful" statement.
4. **The sustainability case**, citing `04-sustainability-case-and-metrics.md`
   rather than restating general environmental sentiment.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file |
| `roadmap.md` | Staged acquisition → safety → restoration → calibration → integration program |
| `01-analog-era-restoration-and-reuse.md` | Vacuum-tube test gear, analog oscilloscopes, signal/function generators, analog meters, mechanical/electromechanical calculators, amateur-radio equipment |
| `02-80s-90s-computing-restoration-and-reuse.md` | Legacy PCs/workstations, industrial PLCs, GPIB/SCSI/RS-232 lab instrumentation, legacy networking/telecom gear |
| `03-forgotten-lab-and-telecom-equipment.md` | Out-of-production but still excellent scientific instruments (spectrum analyzers, precision multimeters, frequency counters, legacy telecom test sets) and vendor/community support reality |
| `04-sustainability-case-and-metrics.md` | Cited e-waste, embodied-carbon, and right-to-repair evidence grounding why this program is a real sustainability contribution, not a slogan |
| `05-safety-and-recapping-protocols.md` | Hazard-specific restoration safety: electrolytic capacitor recapping, CRT high-voltage discharge, legacy PCB-containing components, lead-solder handling |

## Relationship to the rest of `AZ-HARDWARE/`

This folder follows the same TRL ladder, claim-class discipline, and
systems-engineering standard as `02-DEVICE-TRACKS/` and
`03-COMPUTATIONAL-CHIPS/` (see `00-FOUNDATIONS/`). Where a restored
instrument is proposed as a component of an existing device track, that
proposal is also recorded in this folder's use-case files and, once
adopted, should be added to that track's own interfaces table.
