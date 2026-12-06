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

## Safety

Laser safety applies even at the "basic bench" stage — eye protection,
beam enclosure, and labeled laser class are required per standard lab laser
safety practice; link `00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`.
