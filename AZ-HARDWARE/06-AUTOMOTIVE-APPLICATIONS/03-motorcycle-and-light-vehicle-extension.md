# Motorcycle and Light-Vehicle Extension

**Status:** TRL 0–1. Honest generalization and limits, no second vehicle
instrumented yet.

## What generalizes directly from `02-fleet-diagnostics-and-sensor-retrofit.md`

- The SAE J1962 connector and SAE J1979 PID application-layer protocol are
  the same standard across the US light-vehicle and (increasingly)
  motorcycle market — the read-only logging pattern itself transfers
  without modification in principle.
- The Product-28-pattern "fixed field set → timestamped append-only log →
  compare against a documented expectation" software design transfers
  directly regardless of vehicle type.

## Where the generalization genuinely breaks down (stated honestly)

- **OBD-II mandate timing differs for motorcycles.** Unlike passenger
  cars/light trucks (federally required to support OBD-II from the 1996
  model year under EPA regulation), on-board diagnostics requirements for
  motorcycles have followed a separate and later regulatory timeline, and
  older or smaller-displacement motorcycles — including most carbureted
  models — may have **no OBD-II port at all**. `02-80s-90s-computing-
  restoration-and-reuse.md` and `01-analog-era-restoration-and-reuse.md` in
  `05-LEGACY-HARDWARE-RESTORATION/` already cover the carbureted/analog-era
  case for non-OBD vehicles generally; this file does not duplicate that
  content, it cross-references it.
- **Duty cycle and sensor placement differ.** A motorcycle's engine-valley
  water-intrusion failure mode (the specific GMT800 knock-sensor pattern
  documented in file 01) does not transfer as a specific prediction to a
  motorcycle; it is cited there as an example of a platform-specific
  design characteristic, not a universal automotive failure mode. Any
  motorcycle-specific failure-mode table would need its own independent
  research pass per make/model before being added here — none is proposed
  in this file.
- **Bus topology varies more.** Many modern motorcycles use CAN, but
  implementation details (connector pinout, which PIDs are actually
  populated) vary far more by manufacturer than in the standardized US
  passenger-vehicle OBD-II connector, and a motorcycle-specific adapter
  cable is typically required even when the underlying protocol is the
  same SAE J1979/ISO 15765-4 standard.

## Scope actually proposed for this file

1. Treat the automotive telemetry pattern (file 02) as a **template**, not
   a plug-and-play solution, for any future motorcycle or light-vehicle
   addition to this program.
2. Before instrumenting any specific motorcycle, repeat the file-01 method
   exactly: identify the actual make/model/year, find its actual documented
   OBD-II support status (or lack thereof) and known failure modes from
   real sources, and only then propose a sensor/logging plan.
3. For pre-OBD (carbureted or early-EFI, non-OBD-II) motorcycles, route to
   `05-LEGACY-HARDWARE-RESTORATION/01-analog-era-restoration-and-reuse.md`'s
   restoration discipline instead of inventing a retrofit diagnostic bus —
   the correct tool there is a multimeter/timing light/compression gauge
   and mechanical inspection, not a CAN logger that does not exist on the
   vehicle.

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| MOTO-R1 | No motorcycle or light vehicle is assumed OBD-II-capable without first checking its actual documented support status | Avoids wasted effort fitting non-existent connectors | Inspection |
| MOTO-R2 | Any future motorcycle-specific failure-mode table follows the same independent-source-citation discipline as file 01 before being added to this folder | Keeps this program's anti-confabulation standard consistent across vehicle types | Inspection |

**Interfaces**

- To be defined per specific future motorcycle (no second vehicle is in
  scope yet); placeholder only.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| MOTO-RISK1 | Assuming a specific motorcycle has OBD-II support it does not have | M | L (wasted adapter purchase) | MOTO-R1 |

## What this file is explicitly not claiming

Not a claim that any specific motorcycle or light vehicle has been studied,
instrumented, or even selected yet. This file exists to state the
generalization honestly — what transfers, what does not, and what the
correct next research step is — rather than to imply a broader automotive
product line already exists.
