# 06 — Automotive Applications: Method and Status

**Folder:** `AZ-HARDWARE/06-AUTOMOTIVE-APPLICATIONS/`
**Status:** TRL 0–1 grounding and planning. No vehicle instrumentation,
retrofit, or sensor installation has been performed. One anchor vehicle
(owner-specified) is used as the concrete case study; no fleet deployment
exists.

## Why this folder exists

AxiomZero was asked to ground automotive and motorcycle applications of
this program's hardware discipline — specifically anchored to a real,
named vehicle: a **2006 Chevrolet Suburban K2500, 6.0L Vortec V8**. This
folder treats that vehicle as the concrete engineering case study the same
way `03-COMPUTATIONAL-CHIPS/` treats the chip-idea inputs: extract the real
engineering intent (reliable, repairable, instrumentable, long-service-life
heavy-duty vehicles as a platform), verify every specification and known
failure mode against real, checkable sources, and propose only what is
actually buildable with today's parts and standards (OBD-II/CAN telemetry,
standard automotive sensors, documented failure-mode repair) — not a
physics claim about the vehicle.

## What this folder is not

- **Not a claim that this repository's (5, 7, 74) braided-winding geometry,
  radion field, or any other Unitary Manifold physics result governs,
  improves, or is "aligned with" how an internal combustion engine,
  drivetrain, or vehicle electrical system operates.** An automobile is a
  mature, extensively characterized mechanical/electrical system; nothing
  in this folder claims otherwise.
- **Not a certified repair manual.** Every specification and failure mode
  below is sourced from manufacturer documentation, published repair-
  industry references, or searchable technical-bulletin-derived sources
  (cited inline), but this folder is a planning/grounding document, not a
  substitute for a factory service manual or a licensed technician's
  in-person diagnosis.
- **Not an emissions-, safety-, or warranty-defeat document.** Any sensor
  retrofit or diagnostic work proposed here is explicitly scoped to
  **read-only data logging** layered on top of the vehicle's existing,
  unmodified OBD-II/CAN systems, not to altering emissions-control
  calibration, safety-system behavior, or factory wiring in a way that
  would violate 40 CFR Part 86 (EPA tampering rules) or state inspection
  requirements.

## Method applied (same discipline as the rest of `AZ-HARDWARE/`)

1. Verify the anchor vehicle's actual specifications and documented failure
   modes against real sources (owner's-manual-derived data, repair-industry
   technical references) — see
   `01-2006-suburban-k2500-6.0l-vortec-case-study.md`.
2. Ground a real, buildable diagnostics/telemetry layer against actual
   automotive standards (SAE J1979 OBD-II PIDs, ISO 15765/SAE J1850 CAN
   physical layers) rather than an invented protocol — see
   `02-fleet-diagnostics-and-sensor-retrofit.md`.
3. Generalize honestly to motorcycles and light vehicles, including where
   the generalization breaks down (different bus standards, different duty
   cycles) — see `03-motorcycle-and-light-vehicle-extension.md`.
4. Ground the sustainability and resilience case in real, cited law and
   lifecycle data, explicitly cross-referencing
   `05-LEGACY-HARDWARE-RESTORATION/` where the same "extend real service
   life rather than replace" logic applies — see
   `04-sustainability-and-fleet-case.md`.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method and status |
| `01-2006-suburban-k2500-6.0l-vortec-case-study.md` | The anchor vehicle: verified specifications, documented failure modes, and Systems Engineering Summary for a long-service-life heavy-duty platform |
| `02-fleet-diagnostics-and-sensor-retrofit.md` | Real OBD-II/CAN telemetry and sensor-retrofit planning, bridging to `12-AZ-IP/28-az-calorimetry-console/`'s existing logging-console pattern |
| `03-motorcycle-and-light-vehicle-extension.md` | Honest extension and limits of the above to motorcycles and other light vehicles |
| `04-sustainability-and-fleet-case.md` | Cited right-to-repair, lifecycle-carbon, and resilience case for extending heavy-duty vehicle service life |
| `schematic-and-block-diagram.md` | TRL-labeled block diagrams for the telemetry/sensor architecture |

Every claim in this folder is either (a) a cited, checkable automotive fact,
or (b) explicitly marked `[ESTIMATE]`/`[VERIFY]` where the anchor vehicle's
exact build sheet (VIN-specific RPO codes) has not been confirmed against
the physical vehicle itself.
