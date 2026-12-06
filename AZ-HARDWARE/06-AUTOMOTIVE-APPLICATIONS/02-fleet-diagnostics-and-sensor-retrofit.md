# Fleet Diagnostics and Sensor Retrofit

**Status:** TRL 1 planning. No hardware purchased or installed.

## Goal

Build a real, standards-compliant, read-only telemetry layer for the anchor
vehicle (and, by extension, any similarly-equipped vehicle) that:

1. Logs OBD-II/CAN data over time rather than only reading a snapshot DTC
   at a shop visit, so the failure modes catalogued in
   `01-2006-suburban-k2500-6.0l-vortec-case-study.md` can be caught trending
   (e.g. slowly rising long-term fuel trim before a P0171 lean code
   actually sets) rather than only after the fact.
2. Reuses this program's existing software logging-console pattern
   (`12-AZ-IP/28-az-calorimetry-console/`, Product 28) as a design template
   for a generalized time-series sensor logger, rather than inventing a new
   logging architecture from scratch.
3. Stays entirely within real, standard automotive protocols — no invented
   bus format, no claim of a novel physical sensing principle.

## Real standards this plan is anchored to

| Standard | What it actually defines | Relevance here |
|---|---|---|
| SAE J1962 | The physical 16-pin OBD-II diagnostic connector | Mandatory physical interface point; present on this vehicle |
| SAE J1979 | The OBD-II "Mode $01–$0A" PID (parameter ID) request/response application-layer protocol | Defines the actual data fields available (coolant temp, long/short-term fuel trim, MAF, engine RPM, calculated load, etc.) without needing manufacturer-specific reverse engineering |
| ISO 15765-4 | CAN-based physical/data-link layer for OBD-II, mandatory on US vehicles starting with the 2008 model year and used earlier by many manufacturers including GM | The GMT800-generation GM vehicles (including this one) use a CAN physical layer; `[VERIFY]` the exact bus speed/variant against the vehicle's own diagnostic documentation before selecting a logger |
| SAE J1850 (VPW) | GM's pre-CAN OBD-II variant, used on some pre-2008 GM vehicles | Noted as the likely alternative if ISO 15765-4 is not confirmed present on this specific VIN; most commodity OBD-II loggers auto-detect which protocol a given vehicle uses, so this is a compatibility-check item rather than a blocking risk |

## Design, generalized from Product 28's pattern

Product 28 (`12-AZ-IP/28-az-calorimetry-console/`) is a software console for
logging and modeling calorimetry data against a defined falsifier protocol.
The reusable pattern — not the calorimetry-specific content — is:

- a defined, fixed set of fields to log (there, calorimetry channels; here,
  OBD-II PIDs),
- a timestamped append-only log,
- a reporting layer that compares logged data against a stated expectation
  (there, the COP falsifier threshold; here, the documented failure-mode
  table) and reports deviation honestly rather than silently.

Applying this pattern to vehicle telemetry is a straightforward, real
software-engineering generalization — not a claim that Product 28 was
designed for vehicles, and not a claim that doing so invokes any physics
result from this repository.

## Proposed PID set (Phase 0, zero/low-cost)

| PID | Field | Why logged |
|---|---|---|
| `$05` | Engine coolant temperature | General health; cross-check against 4L80E transmission's own "TRANSMISSION HOT" thermal-protection thresholds (per the vehicle's documented ~265°F/~275°F warning stages) |
| `$06`/`$07` | Short-term fuel trim, bank 1/2 | Early indicator trending toward the documented intake-gasket lean-code failure mode |
| `$09`/`$0A` (where supported) or equivalent long-term trim PIDs | Long-term fuel trim | Same purpose, longer time constant |
| `$0C` | Engine RPM | General operating-point context |
| `$0D` | Vehicle speed | Correlate load events with the 4L80E's documented TCC apply-speed behavior (45–55 mph range in 4th gear, per GM's own diagnostic documentation) |
| Mode `$03`/`$07` | Stored/pending DTCs | Primary trigger for a maintenance-review flag |

**Hardware for Phase 0:** a commodity, standards-compliant OBD-II Bluetooth
or USB adapter (e.g. an ELM327-chipset-based adapter; many exist from
multiple vendors) paired with open logging software — no custom PCB design
is required for this phase, consistent with this program's "do not invent
hardware where a real, standard part already exists" rule.

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| DIAG-R1 | Logger operates read-only against the OBD-II bus; no Mode `$2E` (write) or reflash commands are ever issued | Preserves AUTO-R1 (emissions/safety-calibration integrity) | Inspection (adapter capability check; software-level command allowlist) |
| DIAG-R2 | Logged data is timestamped and stored append-only, matching Product 28's logging pattern | Enables trend detection, not just snapshot diagnosis | Demonstration |
| DIAG-R3 | Protocol auto-detection (CAN vs J1850 VPW) is confirmed against the physical vehicle before the PID set above is assumed valid | GMT800-era GM vehicles may use either, and `[VERIFY]` is still open for this VIN | Test |

**Interfaces**

- Physical: SAE J1962 connector → commodity OBD-II adapter.
- Data: SAE J1979 PID protocol over ISO 15765-4 or SAE J1850 VPW (auto-
  detected) → adapter → logging software (Product-28-pattern append-only
  store) → human-reviewed report.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| DIAG-RISK1 | Commodity adapter firmware silently supports write-mode commands | L | M | Select an adapter/software combination with a documented read-only mode, or enforce the allowlist in the logging software itself (DIAG-R1) |
| DIAG-RISK2 | Logged data volume/retention becomes unmanageable without a defined review cadence | M | L | Define a fixed review interval (e.g. monthly) as part of the fleet-ownership process, not left open-ended |

## What this file is explicitly not claiming

Not a claim that this telemetry layer is a novel sensing principle — OBD-II
data logging is a mature, widely commercialized practice (fleet-telematics
industry). The only genuinely new element here is reusing this program's
own Product 28 logging-console *pattern* as the software design template,
and tying the logged fields explicitly back to the specific, cited failure
modes of this specific vehicle family.
