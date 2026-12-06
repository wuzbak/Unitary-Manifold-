# 1980s–90s Computing Restoration and Reuse

**Scope:** Early personal/workstation computing, industrial automation,
and instrument-control-era digital equipment, roughly 1980–2000.

## Use case 1 — Legacy PCs and workstations as instrument controllers

- **Era/class:** DOS-era and early-Windows PCs, and Unix workstations
  (e.g. Sun SPARCstation-class machines) originally sold as lab-instrument
  controllers.
- **Restoration need:** power-supply recapping (mandatory on units of this
  age), storage-media replacement (compact-flash-to-IDE or SD-to-SCSI
  adapters are a well-established, off-the-shelf solution — buy the
  adapter, do not attempt to keep failing spinning media running),
  battery replacement for any CMOS/NVRAM.
- **Named use case:** running original GPIB/IEEE-488 instrument-control
  software for a restored instrument from Use Case 2 below, where the
  original software is the only maintained driver for that instrument and
  rewriting a modern driver is not justified for a single unit. This is
  genuinely the single most common reason to keep a legacy PC running: it
  is the only thing that still speaks to a specific restored instrument's
  original control software.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 2 — GPIB / SCSI / RS-232 lab instrumentation

- **Era/class:** 1980s–90s programmable lab instruments (spectrum
  analyzers, signal generators, precision multimeters, frequency counters)
  using IEEE-488 (GPIB), RS-232, or SCSI interfaces.
- **Restoration need:** recapping, recalibration against a traceable
  modern reference (mandatory, per `roadmap.md` Phase 3), and interface
  adaptation via a USB-GPIB or RS-232-to-USB adapter (both are real,
  currently-manufactured, off-the-shelf products — this is an adaptation,
  not a restoration-engineering problem).
- **Named use case:** direct extension of
  `04-EXISTING-TECH-SURVEY/sensors-calorimetry-metrology.md` — a
  recalibrated legacy spectrum analyzer or precision multimeter is a real,
  usable instrument for `02-DEVICE-TRACKS/01-braided-qubit-coupling-
  testbed/` RF bench work or `05-braided-lattice-materials-screening-
  bench/` electrical characterization, at a fraction of new-instrument
  cost, once its Phase-3 recalibration record exists.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 3 — Industrial PLCs (programmable logic controllers)

- **Era/class:** 1980s–90s industrial PLCs (e.g. early Allen-Bradley,
  Siemens S5-class controllers) often still running real industrial
  processes today, decades past their original support window.
- **Restoration need:** battery replacement for program retention,
  programming-cable/interface adaptation (legacy PLC programming
  interfaces are frequently proprietary; dedicated interface adapters and
  active hobbyist/industrial-support communities exist for the most
  common families — verify specific adapter availability before
  committing to a specific PLC family).
- **Named use case:** safety-interlock logic for a physical device track
  (e.g. a hard-wired, PLC-based ventilation/gas-sensor interlock for
  `02-DEVICE-TRACKS/03-calorimetry-cold-fusion-falsifier-rig/`) —
  PLCs are specifically well-suited to this because their logic is simple,
  auditable, and does not depend on a general-purpose OS that could be
  compromised or crash; this is a genuine engineering reason to prefer an
  old PLC over a new microcontroller for a safety-critical interlock, not
  a nostalgia choice.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`
  (industrial PLCs are a documented right-to-repair battleground —
  manufacturers increasingly push replacement over repair; restoring one
  is a direct, concrete exercise of the right-to-repair principle this
  program cites).

## Use case 4 — Legacy networking and telecom test gear

- **Era/class:** 1990s network analyzers, cable testers, and early
  telecom test sets (T1/E1 test sets, early Ethernet/token-ring test
  equipment).
- **Restoration need:** recapping, battery replacement, and — critically —
  an honest assessment of whether the specific legacy protocol being
  tested (e.g. token ring) is still relevant to any current AxiomZero
  need before investing restoration time.
- **Named use case:** general facility/network-infrastructure
  troubleshooting only, where applicable; this is the one use-case
  category in this file where, after honest assessment, a specific unit
  may simply be a museum/education piece rather than an active-use tool —
  stated plainly rather than inventing a use case to justify restoration.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## What is deliberately not proposed in this file

As in `01-analog-era-restoration-and-reuse.md`: no claim that any restored
80s/90s computing or lab-automation hardware embodies or is "aligned with"
this repository's physics. Every use case is justified on real, named,
present-tense engineering grounds.
