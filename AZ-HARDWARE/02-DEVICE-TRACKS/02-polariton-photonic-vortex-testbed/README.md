# Device Track 02 — Polariton/Photonic Vortex Testbed

**Status:** TRL 0–1. No optical bench has been purchased or built.

## What this track is

The physical-hardware extension of `12-AZ-IP/29-az-polariton-vortex-
analyzer` (Product 29, a software analyzer for polariton vortex signatures).
Near-term, this means validating the **classical optics** of orbital-
angular-momentum (OAM) vortex beams on a standard optics bench — a mature,
well-understood field independent of this repository's physics — as the
honest, buildable first rung, before any claim about polariton
(light-matter quasiparticle) physics specifically.

## Near-term step

A basic bench: laser source, vortex phase plate or spatial light modulator,
CCD/CMOS camera, following standard published OAM-beam characterization
methods. This validates optical-vortex generation and detection generally;
it does not by itself test anything specific to polaritons or to this
repo's theory.

## What this track is explicitly not claiming

- Not a claim that polariton microcavity hardware exists, is being
  fabricated, or is within this program's current capability (microcavity
  growth requires MBE-class semiconductor fabrication, not a benchtop
  build).
- Not a claim that Product 29's software analyzer has been validated
  against any real optical signal yet.

## Dependencies and gates

Gated behind Phase 0 software validation and, for anything beyond classical
OAM-beam optics, an actual university optics-lab or semiconductor-growth
partnership (see `01-ROADMAP/bridges-to-next-gen-hardware.md` Bridge 2).

## Systems Engineering Summary

Per `00-FOUNDATIONS/systems-engineering-standards.md`.

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| TRK-02-R1 | Bench generates a detectable optical vortex beam with measurable topological charge | Establishes the bench actually produces the classical phenomenon under test | Test (camera-captured interference pattern, charge counted against known phase-plate spec) |
| TRK-02-R2 | Product 29 software output is compared against the measured beam profile and the comparison is reported regardless of outcome | Converts Product 29 from untested software to a validated-or-not tool | Analysis (software output vs. measured profile) |

**Interfaces**

- Optical: laser → vortex phase plate/SLM → camera (free-space optical
  path; beam alignment tolerances `[INTERFACE TBD]` until a specific
  phase-plate part is selected).
- Data: camera frame capture → Product 29 software input format.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| TRK-02-RISK1 | Laser eye exposure during alignment | M | H | Enclosed beam path, laser safety goggles rated to the specific wavelength/class, written alignment procedure before first power-on |
| TRK-02-RISK2 | SLM/phase-plate vendor lead time | M | L | Order early in Phase 3; do not block Phase 0/1 software work on it |

## Safety

Laser safety applies even at the "basic bench" stage — eye protection,
beam enclosure, and labeled laser class are required per standard lab laser
safety practice; link `00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`.
