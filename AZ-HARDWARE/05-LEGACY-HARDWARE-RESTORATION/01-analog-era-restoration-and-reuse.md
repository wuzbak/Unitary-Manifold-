# Analog-Era Restoration and Reuse

**Scope:** Pre-digital and early-digital test equipment and tools — roughly
1930s vacuum-tube era through 1970s analog solid-state instruments.

Each use case below follows the method in `README.md`: era/class, what
needs restoring, named use inside AxiomZero's work, and sustainability
case.

## Use case 1 — Vacuum-tube signal generators and oscillators

- **Era/class:** 1940s–1960s tube-based RF/audio signal generators
  (e.g. HP 200-series audio oscillators, military-surplus tube signal
  generators).
- **Restoration need:** electrolytic capacitor replacement (mandatory —
  see Phase 1/2 of `roadmap.md`), tube testing/replacement (many common
  receiving tubes remain in production or stock today), dial/pot cleaning.
- **Named use case:** a low-cost, easily repaired audio/RF stimulus source
  for bench testing on `02-DEVICE-TRACKS/` tracks that do not need
  calibrated precision (e.g. generating a test tone for Product 28's
  calorimetry console logging pipeline during development, independent of
  the actual electrolysis measurement itself).
- **Direct literacy bridge:** restoring and operating real vacuum-tube
  circuitry is also the single most concrete, hands-on way to build real
  engineering literacy in vacuum-electronics behavior (plate
  characteristics, filament warm-up, high-voltage safety) referenced
  honestly in `03-COMPUTATIONAL-CHIPS/04-EXISTING-TECH-SURVEY/
  neuromorphic-unconventional-computing.md`'s nanoscale vacuum-channel
  transistor entry — a real, low-cost way to build intuition for the
  general category (thermionic/ballistic vacuum electron behavior)
  without any claim that 1950s tube circuitry is the same device as a
  2017 nanoscale vacuum-channel transistor.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 2 — Analog CRT oscilloscopes

- **Era/class:** 1960s–1980s analog (non-digital-storage) CRT
  oscilloscopes (e.g. Tektronix 400/2200-series, HP 1740-series).
- **Restoration need:** electrolytic recapping, CRT high-voltage
  discharge and inspection **before any internal work** (mandatory, see
  `05-safety-and-recapping-protocols.md`), probe compensation check.
- **Named use case:** a real, independent cross-check instrument for
  waveform sanity-checking in `02-DEVICE-TRACKS/02-polariton-photonic-
  vortex-testbed/` and `03-calorimetry-cold-fusion-falsifier-rig/`
  bench debugging (verifying a signal exists and looks qualitatively
  correct) ahead of or alongside a modern digital scope used for the
  actual quantitative measurement recorded against a requirement.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 3 — Analog panel meters and precision multimeters

- **Era/class:** moving-coil analog panel meters and 1970s–80s precision
  benchtop multimeters (e.g. Fluke 8840A-class instruments).
- **Restoration need:** recalibration against a traceable modern reference
  (mandatory per `roadmap.md` Phase 3 before use in any requirement
  verification), battery/connector replacement, reference-voltage drift
  check for any internal voltage reference.
- **Named use case:** secondary/cross-check voltage and current
  measurement across any `02-DEVICE-TRACKS/` bench, recorded only after
  Phase 3 recalibration — never used as the sole instrument for a
  requirement's pass/fail threshold without that recalibration record.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 4 — Mechanical and electromechanical calculators

- **Era/class:** pre-electronic mechanical calculators (e.g. Curta,
  Facit, Marchant) and early electromechanical desktop calculators.
- **Restoration need:** mechanical cleaning/lubrication, no electrical
  hazard for purely mechanical units.
- **Named use case:** **educational/demonstration use only** — these are
  genuinely excellent teaching tools for explaining mechanical
  computation and number representation to visitors, students, or in
  `AOS/` documentary production content, but are not proposed as a
  working component of any measurement or compute track. Stated plainly
  to avoid implying a mechanical calculator has any role in the
  computational-chips track.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`
  (preservation of working mechanical artifacts independent of
  electronics e-waste streams).

## Use case 5 — Amateur ("ham") radio equipment

- **Era/class:** 1960s–1980s tube or early-solid-state amateur radio
  transceivers and test equipment (e.g. SWR/power meters, dummy loads,
  frequency counters).
- **Restoration need:** full electrolytic recap, RF alignment check
  against a traceable frequency reference, antenna/dummy-load inspection.
- **Named use case:** low-cost RF test equipment (power meters, dummy
  loads, frequency counters) usable across any RF-adjacent bench work in
  `02-DEVICE-TRACKS/`, and a genuinely real emergency-communications/
  resilience capability independent of any AxiomZero-specific claim —
  amateur radio's value as infrastructure-independent communication is
  well-established and does not need this repository's physics to
  justify it.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## What is deliberately not proposed in this file

No claim that any analog-era device "proves," "implements," or is
"aligned with" the (5,7,74) braid structure, the radion field, or any
other Unitary Manifold physics claim. Every use case above is justified on
its own real, mundane engineering merits (cost, repairability,
independent cross-check value, education) exactly as stated in
`README.md`'s "What this folder is not" section.
