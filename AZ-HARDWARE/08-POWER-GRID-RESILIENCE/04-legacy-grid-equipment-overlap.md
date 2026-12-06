# Legacy Grid Equipment Overlap

**Status:** Cross-reference document, TRL 0–1. Links this track to
`05-LEGACY-HARDWARE-RESTORATION/` rather than duplicating it.

## Why this overlap exists

Grid-adjacent legacy equipment (older SCADA terminals, electromechanical
protective relays, legacy telecom test sets used for utility communication
circuits, older frequency-reference/timebase instruments relevant to
synchrophasor-style time-synchronization literacy) is squarely inside the
scope `05-LEGACY-HARDWARE-RESTORATION/` already covers in general terms.
This file exists only to point at the specific overlap, not to re-derive
it.

## Specific cross-references

| This folder's need | Already covered in `05-LEGACY-HARDWARE-RESTORATION/` |
|---|---|
| Understanding pre-digital electromechanical protective relays (precursors to today's digital protective relays used in FLISR-capable substations) | `02-80s-90s-computing-restoration-and-reuse.md`'s "industrial PLCs as safety interlocks" use case covers the closely related discipline of restoring and safely operating legacy industrial control/interlock hardware; the same safety-first, recalibration-before-use discipline applies directly to any electromechanical relay restoration |
| Legacy telecom test sets (used historically for utility pilot-wire/communication-based protection schemes) | `03-forgotten-lab-and-telecom-equipment.md`'s "legacy telecom test sets" use case, including its explicit "vendor and community support reality" acquisition-gating section |
| Precision frequency/timebase references (conceptually relevant to the time-synchronization requirement underlying synchrophasor measurement, per `02-microgrids-and-distributed-resilience.md` and file 01's NASPInet citation) | `03-forgotten-lab-and-telecom-equipment.md`'s "legacy frequency counters/rubidium references" use case, including its Phase 3 recalibration-before-use gate |

## What this file adds beyond a pointer

Nothing claims that owning or restoring any of the above legacy instruments
grants AxiomZero any capability to interact with, monitor, or interconnect
with actual utility SCADA or protection systems — those remain utility-
owned, access-controlled, and regulated infrastructure regardless of what
general-purpose test equipment AxiomZero restores. This file's only
function is literacy and equipment-category cross-reference, consistent
with `03-grounded-axiomzero-contribution-and-partnership-path.md`'s scope
boundary.

## Systems Engineering Summary

Not applicable as a standalone track — this file is a cross-reference. Any
requirement, interface, or risk associated with the specific restoration
work named above is already carried by the relevant
`05-LEGACY-HARDWARE-RESTORATION/` file and is not restated here to avoid
divergent/duplicate requirement IDs.
