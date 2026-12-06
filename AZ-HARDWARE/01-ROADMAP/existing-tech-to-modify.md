# Existing Tech to Modify (Not Invent From Scratch)

Each device track should start from an existing, commercially or
academically available instrument/platform and ask "what does this need to
measure/do differently," rather than designing a novel instrument from zero.
This file lists the starting platforms per track. Prices are order-of-
magnitude and must be re-quoted from an actual vendor before any purchase.

## Braided-qubit coupling (Track 01)

- **Starting platform:** cloud QPU access (IBM Quantum, IonQ, Quantinuum) —
  no physical purchase required for the near-term step (see
  `02-DEVICE-TRACKS/01-.../README.md`).
- **If a physical coupling element is ever pursued:** standard microwave/RF
  lab equipment (vector network analyzer, cryostat access) — this is
  university-core-facility-class equipment, not something to build from
  scratch; access, not invention, is the gating resource.

## Polariton/photonic vortex (Track 02)

- **Starting platform:** a basic optical bench (laser source, beam splitters,
  spatial light modulator or vortex phase plate, CCD/CMOS camera) — the
  kind of setup used in standard orbital-angular-momentum (OAM) optics
  teaching labs. Commercial vortex phase plates and SLMs are off-the-shelf
  products (several vendors sell them; a specific vendor/price must be
  quoted before purchase, not assumed here).
- **Not a starting point:** fabricating a novel polariton microcavity from
  scratch — that is a specialized semiconductor-growth capability (MBE),
  far beyond a benchtop build; any polariton-specific work should begin as
  a university-partnership literature/collaboration question, not a DIY
  fabrication target.

## Calorimetry / cold-fusion COP falsifier (Track 03)

- **Starting platform:** a standard Pd/D (or Pd/H control) electrolysis cell
  with a commercial or DIY-calibrated calorimeter (Seebeck or
  isoperibolic-style), the same class of apparatus used in the published
  cold-fusion/LENR calorimetry literature (both for and against excess-heat
  claims — cite specific papers before design, do not assume a result).
  This is the cheapest and most mature track; off-the-shelf electrolysis
  glassware, a precision temperature-logging setup, and a controlled power
  supply are all standard lab-supply items.

## CMB birefringence (Track 04)

- **Starting platform:** none proposed as a competing build. LiteBIRD is a
  satellite mission; no benchtop instrument competes with it. The "existing
  tech" here is monitoring/engagement infrastructure: published LiteBIRD
  collaboration materials, arXiv preprint tracking, and (if ever pursued) a
  formal data-sharing or citation relationship — not hardware.

## Braided-lattice materials screening (Track 05)

- **Starting platform:** standard small-sample materials characterization
  equipment already common in teaching/research labs — four-point-probe
  resistivity measurement, basic XRD access (often available as paid
  university core-facility time), and a controlled-atmosphere small furnace
  for sample annealing. Extends Product 30's existing screening-engine
  software outputs as the candidate list to physically test, rather than
  inventing new candidate materials from the hardware side.

## Computational chips (separate track, `03-COMPUTATIONAL-CHIPS/`)

- See that folder directly. The existing tech to modify, if this track ever
  moves past literature survey, is the already-published vacuum-channel
  transistor (NASA Ames/Glenn, 2017) and tantala-photonics
  (soliton-microcomb research groups) device classes — i.e., partnering
  with or licensing from groups that have already built these, not
  independently re-deriving them in a home lab.
