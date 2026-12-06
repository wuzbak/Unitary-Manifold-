# 08 — North America Power Grid Resilience: Method and Status

**Folder:** `AZ-HARDWARE/08-POWER-GRID-RESILIENCE/`
**Status:** TRL 0–1 research/grounding pass. No grid hardware, utility
partnership, or interconnection of any kind exists. This folder follows
the same "precursor and partnership path" pattern already established by
`02-DEVICE-TRACKS/04-cmb-birefringence-precursor-and-partnership-path/` —
real utility transmission/distribution grid infrastructure is safety-
critical, heavily regulated (NERC, FERC, state public-utility commissions),
and not something AxiomZero can build, operate, or modify independently.

## Why this folder exists

AxiomZero asked for a dedicated, "self-healing and sustainable operations
and functions" focus on the North American power grid. This folder grounds
that request in the real, already-deployed technology that term refers to
in the utility industry (it is not a new idea — it is an active,
multi-decade utility engineering discipline), identifies what AxiomZero
can honestly contribute given that it is not a utility, and ties the
program back to this repository's own existing hardware tracks where a
real, bounded contribution exists (materials screening, sensor/telemetry
literacy, legacy test-equipment restoration).

## What "self-healing grid" actually means (grounded, not a metaphor)

Verified in this pass against utility-industry and academic sources: a
"self-healing" distribution grid is a real, deployed engineering system
built from **FLISR** (Fault Location, Isolation, and Service Restoration)
running inside an **ADMS** (Advanced Distribution Management System),
supported by automated switching hardware, fault indicators, and
increasingly **synchrophasor/PMU** (phasor measurement unit) wide-area
monitoring. This is not a loose metaphor and not a new AxiomZero concept —
see `01-self-healing-grid-technology-survey.md` for the full, cited
technology description and a real, named utility deployment case study
(AEP Ohio).

## What this folder is not

- **Not a claim that AxiomZero can build, operate, interconnect with, or
  modify any actual utility transmission or distribution grid
  infrastructure.** That is safety-critical, NERC/FERC/state-PUC-regulated
  infrastructure requiring utility ownership, licensed personnel, and
  formal interconnection agreements (see IEEE 1547 in
  `02-microgrids-and-distributed-resilience.md`). Nothing in this folder
  proposes bypassing that regulatory reality.
- **Not a claim that this repository's (5,7,74) braided-winding geometry,
  radion field, or any other Unitary Manifold physics result governs,
  predicts, or improves grid self-healing behavior, power flow, or fault
  propagation.** Grid self-healing is standard control-systems and power-
  electronics engineering; nothing here claims otherwise.
- **Not a product pitch to a utility.** This folder is internal planning
  and literacy-building, exactly as `04-cmb-birefringence-precursor-and-
  partnership-path/README.md` frames its own relationship to LiteBIRD.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method, status, and scope boundary |
| `01-self-healing-grid-technology-survey.md` | Real, cited survey of FLISR/ADMS/DACR self-healing technology and a named utility deployment case study |
| `02-microgrids-and-distributed-resilience.md` | Real interconnection/microgrid-controller standards (IEEE 1547, IEEE 2030.8) and distributed-resilience concepts |
| `03-grounded-axiomzero-contribution-and-partnership-path.md` | The honestly-scoped AxiomZero contribution: literacy, small-scale monitoring demonstration, materials-screening relevance, and a partnership-path analog to the CMB-birefringence track |
| `04-legacy-grid-equipment-overlap.md` | Where this folder's interests overlap with `05-LEGACY-HARDWARE-RESTORATION/` (legacy telecom/SCADA/electromechanical relay equipment) |
| `schematic-and-block-diagram.md` | TRL-labeled block diagram of the small-scale monitoring demonstration proposed in file 03 |
