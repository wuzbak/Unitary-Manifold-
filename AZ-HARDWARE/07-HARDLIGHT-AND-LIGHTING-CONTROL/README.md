# 07 — Hardlight and Lighting Control: Method and Status

**Folder:** `AZ-HARDWARE/07-HARDLIGHT-AND-LIGHTING-CONTROL/`
**Status:** TRL 0–1 research/grounding pass complete. No lighting rig,
controller, or optical hardware has been built.

## Why this folder exists

AxiomZero asked for an external, honest look at "hardlight" and lighting
control and "holographic attempts," with explicit instruction to focus on
**what failed and why**, on the premise that "currently solutions are NOT
novel, ours are," and to find real paths and roadmaps. An earlier version
of this folder named a specific artist collective as the review target by
mistake — that name was offered to the program only as inspiration/
direction, not as a technical prior-art target to evaluate, and has been
removed per steward correction; it is not reproduced anywhere in this
folder. This folder now applies the same discipline used everywhere else
in `AZ-HARDWARE/` to the correct target instead: verify the real, peer-
reviewed physical reasons volumetric/holographic display technology has
struggled, survey real and recent prior art that attacks those specific
bottlenecks, and then honestly test the premise that AxiomZero's own
contribution could be genuinely novel — rather than asserting novelty
first and backfilling a justification.

## What this folder concludes, stated up front

- Two real, peer-reviewed prior-art technologies were reviewed as the
  correct technical baseline for a "hard light" claim: an acoustic-trap
  volumetric display (Hirayama *et al.*, *Nature* 2019) and metasurface-
  based 3D vectorial holography (two 2025–2026 *Light: Science &
  Applications* papers). Both are real, working or proof-of-concept
  physical hardware attacking the same structural bottlenecks catalogued
  below — not projection/video-art software. See
  `01-external-prior-art-review-acoustic-and-metasurface-displays.md` for
  the full review, including an explicit, bounded note on the honest
  (thematic, not physical) relationship between this review's standing-wave
  acoustics and this repository's own `BRAIDED_SOUND_SPEED` constant.
- True volumetric/holographic 3D display has real, well-characterized
  physical bottlenecks (space-bandwidth product, coherent-illumination
  speckle, computation and data-rate cost) that are not solved by better
  software alone, and have not been solved by any technology reviewed in
  this pass — see `02-why-holographic-and-volumetric-displays-have-failed.md`.
- **This folder does not propose that AxiomZero has solved, or is about to
  solve, true volumetric holography.** The honest, buildable novelty this
  folder identifies instead is a **sensor-telemetry-driven, real-time
  generative lighting-control system** — a genuinely different product
  category from a true holographic display, buildable today with standard
  lighting-control hardware, and directly useful for this program's own
  bench work and the `AOS/` documentary production packet already in this
  repository. See `03-lighting-control-grounded-applications.md` and
  `04-grounded-near-term-path-and-roadmap.md`.

## What this folder is not

- Not a claim that AxiomZero has built, or has a near-term path to, a true
  light-field/holographic 3D display competitive with the reviewed prior
  art.
- Not a claim that the reviewed acoustic-trap or metasurface prior art is
  deficient, novel, or correct in any particular technical direction — both
  are characterized here strictly from their own published, peer-reviewed
  text, with explicit notes on what could not be independently confirmed
  in this pass (see
  `01-external-prior-art-review-acoustic-and-metasurface-displays.md`'s
  "what could not be verified" section).
- Not a physics claim. No part of this folder claims that this repository's
  (5,7,74) braided-winding geometry, radion field, or any other Unitary
  Manifold result governs or is embodied by any lighting, projection, or
  display hardware.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method, status, and the up-front honest conclusion |
| `01-external-prior-art-review-acoustic-and-metasurface-displays.md` | Peer-reviewed external prior-art review: acoustic-trap volumetric display (*Nature* 2019) and metasurface 3D vectorial holography (*Light: Science & Applications* 2025–2026), with a bounded, explicitly-non-physical note on the thematic relationship to this repository's `BRAIDED_SOUND_SPEED` constant |
| `02-why-holographic-and-volumetric-displays-have-failed.md` | Real, cited physical/engineering failure modes of volumetric and holographic 3D display technology |
| `03-lighting-control-grounded-applications.md` | Real, standard lighting-control protocols and how a sensor-driven generative system is actually built |
| `04-grounded-near-term-path-and-roadmap.md` | The honest novelty case and a TRL-staged roadmap |
| `schematic-and-block-diagram.md` | TRL-labeled block diagram of the proposed system |

## A note on a steward correction applied in this revision

An earlier version of this folder named a specific artist collective as
the review target for this folder's "external review" file. The steward
clarified that name was given to the program as direction/inspiration
only, not as a technical prior-art target to be evaluated, and that the
earlier framing was a misunderstanding on this program's part, not a
finding about those artists. That earlier file has been removed in full
(not merely edited) and is not referenced, quoted, or reproduced anywhere
in this folder. `01-external-prior-art-review-acoustic-and-metasurface-
displays.md` reviews a different, correctly-scoped target instead: real,
peer-reviewed physical display hardware.
