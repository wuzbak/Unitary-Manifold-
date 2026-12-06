# Schematic and Block Diagram — Automotive Telemetry

**Status:** TRL 1 planning diagram; no physical build.

## Phase 0 — read-only OBD-II telemetry (anchor vehicle)

```
 [2006 Suburban K2500, 6.0L LQ4]
          |
          | SAE J1962 16-pin connector (existing, factory)
          v
 [Commodity OBD-II adapter, ELM327-class]
          |
          | SAE J1979 PID protocol
          | over ISO 15765-4 (CAN) or SAE J1850 (VPW) — [VERIFY which, per VIN]
          v
 [Logging software — Product-28-pattern]
   - fixed PID set (coolant temp, fuel trim x2, RPM, speed, DTCs)
   - timestamped append-only store
   - read-only: no Mode $2E / reflash commands issued (DIAG-R1)
          |
          v
 [Human-reviewed report]
   - trend view (e.g. long-term fuel trim drift -> early P0171 warning)
   - compared against the documented failure-mode table
     (01-2006-suburban-k2500-6.0l-vortec-case-study.md)
```

## Phase 1 (future, not yet scoped) — fleet/multi-vehicle extension

Not designed yet. Would require: (a) a second instrumented vehicle with its
own file-01-style verified case study, (b) a shared logging-software schema
generalized beyond this single vehicle's PID set, (c) a review cadence
(SUST-R1/DIAG-RISK2) that scales beyond one vehicle's data volume. No
timeline is proposed for Phase 1 in this document.

## What this diagram does not show

No physical sensor beyond the factory-installed OBD-II interface is shown
or proposed in Phase 0 — this is a data-logging architecture, not a new
physical-sensor design. Any future physical sensor addition (e.g. an
aftermarket EGT probe) would require its own Systems Engineering Summary
entry before being added to this diagram.
