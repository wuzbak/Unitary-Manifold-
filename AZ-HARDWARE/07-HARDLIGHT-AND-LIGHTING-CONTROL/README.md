# 07 — Hardlight and Lighting Control: Method and Status

**Folder:** `AZ-HARDWARE/07-HARDLIGHT-AND-LIGHTING-CONTROL/`
**Status:** TRL 0–1 research/grounding pass complete. No lighting rig,
controller, or optical hardware has been built.

## Why this folder exists

AxiomZero asked for an external, honest look at "hardlight" and lighting
control — specifically naming the artist collective **NoiseFold (Cory
Metcalf and David Stout)** and "holographic attempts," with explicit
instruction to focus on **what failed and why**, on the premise that
"currently solutions are NOT novel, ours are," and to find real paths and
roadmaps. This folder applies the same discipline used everywhere else in
`AZ-HARDWARE/`: verify what the named external work actually is before
characterizing it, verify the real physical reasons volumetric/holographic
display technology has struggled, and then honestly test the premise that
AxiomZero's own contribution could be genuinely novel — rather than
asserting novelty first and backfilling a justification.

## What this folder concludes, stated up front

- NoiseFold is real, independently verified, generative real-time visual
  **art** (software-driven procedural 3D form generation, performed and
  projected since 2003/2006) — not a physical "hard light" volumetric
  display technology, and not a holographic-hardware company. See
  `01-noisefold-external-review.md` for the full, careful distinction.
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
- Not a claim that NoiseFold's work is deficient, novel, or correct in any
  particular technical direction — it is characterized here strictly from
  publicly available description of their own practice, with explicit
  notes on what could not be independently confirmed in this pass (see
  `01-noisefold-external-review.md`'s "what could not be verified"
  section).
- Not a physics claim. No part of this folder claims that this repository's
  (5,7,74) braided-winding geometry, radion field, or any other Unitary
  Manifold result governs or is embodied by any lighting, projection, or
  display hardware.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method, status, and the up-front honest conclusion |
| `01-noisefold-external-review.md` | Careful, cited external review of NoiseFold (Cory Metcalf & David Stout): what is verified, what is not |
| `02-why-holographic-and-volumetric-displays-have-failed.md` | Real, cited physical/engineering failure modes of volumetric and holographic 3D display technology |
| `03-lighting-control-grounded-applications.md` | Real, standard lighting-control protocols and how a sensor-driven generative system is actually built |
| `04-grounded-near-term-path-and-roadmap.md` | The honest novelty case and a TRL-staged roadmap |
| `schematic-and-block-diagram.md` | TRL-labeled block diagram of the proposed system |

## A note on web research limits in this pass

One direct fetch of NoiseFold's own website (`noisefold.com`) failed in
this research pass due to a DNS/network-resolution error in the research
environment, not a content problem. The characterization in
`01-noisefold-external-review.md` is therefore built from independently
retrieved search-engine snippets of NoiseFold's own artist statement (as
reproduced on their own site and on Artsy, a third-party art-market
platform), not a full site read. This limitation is stated explicitly
rather than papered over, and the review is scoped to only what those
snippets actually support.
