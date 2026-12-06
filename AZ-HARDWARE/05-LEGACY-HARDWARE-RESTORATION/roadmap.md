# Legacy Hardware Restoration — Roadmap

**Status:** TRL 1–2 planning for the program as a whole; individual
restoration projects reach TRL 3 quickly once a specific unit is acquired
(most restoration work is repair/recalibration of an already-real design,
not a new design).

## Phase 0 — Inventory and acquisition criteria ($0–low cost)

1. Define acquisition criteria per use case (see the three use-case files):
   known-good service manual availability, realistic parts availability
   (especially electrolytic capacitors, CRTs, and any application-specific
   ICs), and a named target use inside `02-DEVICE-TRACKS/` or general
   operations before any unit is acquired. No acquisition without a named
   use case — this prevents the program from becoming an unstructured
   collection.
2. Prioritize units with publicly available schematics/service manuals
   (a real, checkable availability criterion) over units requiring
   reverse-engineering, which multiplies restoration risk and time.

## Phase 1 — Safety-first teardown and assessment (low cost, time-intensive)

1. Every unit passes the relevant checklist in
   `05-safety-and-recapping-protocols.md` before power-on: visual
   inspection for leaked/bulging electrolytic capacitors, inspection for
   any legacy PCB-containing components (older transformers/capacitors in
   pre-1980s gear — see that file), and a controlled, resistor-bled
   high-voltage discharge for any CRT-based unit before any internal work.
2. Document the unit's as-found condition (photos, read-out of any
   existing calibration stickers/logs) before any repair, so the
   before/after restoration result is itself honestly recorded.

## Phase 2 — Restoration (recapping, repair, cleaning)

1. Replace electrolytic capacitors proactively on any unit more than ~20
   years old, even if not visibly failed — this is standard, well-
   established vintage-electronics restoration practice (electrolytic
   capacitors have a finite wet-electrolyte lifespan independent of visible
   failure), not an AxiomZero-specific claim.
2. Clean switch/potentiometer contacts, re-seat socketed components
   (tubes, early ICs), and inspect/replace any obviously degraded wiring
   insulation.

## Phase 3 — Recalibration and verification

1. Recalibrate against a traceable modern reference instrument where the
   restored unit's intended use requires stated accuracy (per the
   Systems Engineering Standard's verification-method discipline) — do not
   assume factory-spec accuracy is retained after decades without
   verification.
2. Record the recalibrated unit's actual measured accuracy/uncertainty,
   not its original factory specification, as the number used in any
   downstream device-track requirement.

## Phase 4 — Interface adaptation and integration

1. Adapt legacy interfaces (GPIB, RS-232, DIN connectors, proprietary bus
   formats) to current data-logging needs using well-established, already
   -available adapters (USB-GPIB controllers, RS-232-to-USB adapters) —
   buy the adapter, do not redesign the legacy protocol.
2. Record the specific restored unit, its recalibrated accuracy, and its
   adapted interface in the relevant `02-DEVICE-TRACKS/` track's
   interfaces table once adopted.

## Phase 5 — Documentation and knowledge preservation

1. Publish the as-found condition, restoration steps taken, and final
   recalibration result for each restored unit as a durable record —
   this is itself a sustainability and resilience contribution (see
   `04-sustainability-case-and-metrics.md`): documented restoration
   knowledge outlives any single restored unit and can be reused by
   anyone facing the same failure mode in the same equipment class.

## Gates

No unit proceeds past Phase 1 without passing the relevant safety
checklist. No unit is used in a device track's actual measurement
(Phase 4) without a Phase 3 recalibration record.
