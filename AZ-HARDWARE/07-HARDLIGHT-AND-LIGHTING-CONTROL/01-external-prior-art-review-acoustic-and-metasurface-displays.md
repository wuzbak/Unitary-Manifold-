# External Prior-Art Review — Acoustic-Trap and Metasurface Volumetric/Holographic Displays

**Status:** External prior-art review, sourced from peer-reviewed,
independently retrieved publications. This file replaces an earlier
version of this review that was scoped, by direction, to an artist
collective named for inspiration only and not intended as a technical
prior-art target. That earlier scoping was a steward-flagged
misunderstanding on this program's part, not a finding about the named
artists' work; it has been removed and is not reproduced here. This file
instead reviews real, peer-reviewed, physically-grounded display
technologies that are directly relevant prior art for a "hard light"
display claim, and is held to the same citation and anti-confabulation
discipline as the rest of `AZ-HARDWARE/`.

## 1. Acoustic-trap volumetric display (real, peer-reviewed, working hardware)

**Source:** Hirayama, R., Martinez Plasencia, D., Masuda, N., *et al.*
"A volumetric display for visual, tactile and audio presentation using
acoustic trapping." *Nature* **575**, 320–323 (2019).

- The **multimodal acoustic trap display (MATD)** traps a single small
  particle in mid-air using phased ultrasonic transducer arrays (standing
  acoustic wave fields), then illuminates the particle with red/green/blue
  light while rapidly scanning it through the display volume fast enough
  for persistence-of-vision to read it as a continuous 3D image.
- The same acoustic field that positions the particle is also used, via
  amplitude modulation and phase control, to deliver simultaneous
  **audible sound and tactile (haptic) feedback** at the same physical
  point — a single underlying physical mechanism (acoustophoresis, i.e.
  radiation-pressure trapping in a standing ultrasonic wave) doing all
  three jobs at once.
- This is **real, working, physically demonstrated volumetric hardware**
  (not a rendered or projected image), independently peer-reviewed and
  published in *Nature* — a materially stronger prior-art reference than
  any projection/video-art practice, and the correct category for a "hard
  light" claim to be measured against.
- **Known limits (stated in the source, not invented here):** the display
  volume and brightness are limited by how fast and how far a single
  trapped particle can be scanned and by the acoustic-trap geometry of the
  transducer array; this is a single-point-scanned system (one particle
  at a time, swept through the volume), not a simultaneous full-volume
  illumination method, and it shares the same persistence-of-vision
  frame-rate dependency already reviewed in
  `02-why-holographic-and-volumetric-displays-have-failed.md` for other
  swept-volume approaches.

## 2. Metasurface-based 3D vectorial holography (real, peer-reviewed, recent)

**Sources:** two 2025–2026 papers in *Light: Science & Applications*
(Nature-family, open-access): "Longitudinally engineered metasurfaces for
3D vectorial holography" and "Metasurfaces enable sculpting light in three
dimensions."

- A **metasurface** is an engineered, sub-wavelength-patterned optical
  surface (not a conventional lens or spatial light modulator) that can
  control the **phase and polarization** of light independently at each
  pixel, at length scales smaller than the wavelength of visible light.
- The reviewed work demonstrates **longitudinal intensity shaping** —
  controlling how a holographic image forms and varies *along the
  propagation direction* of the light, not only across a single flat
  plane — which the source explicitly states is "a key requirement for
  constructing 3D holographic projections," and a **dual-layer modulation**
  approach that "sculpts the light field in 3D space" so that "information
  is no longer confined to a single plane but is intricately distributed
  across space."
- This is a direct, modern, peer-reviewed attack on the same
  **space-bandwidth product** bottleneck already catalogued in
  `02-why-holographic-and-volumetric-displays-have-failed.md` — sub-
  wavelength metasurface pixels (rather than the "relatively large pixel
  pitch of conventional spatial light modulators" cited there) are the
  specific, named mechanism by which this newer work tries to push past
  that wall. It is explicitly flagged as a proof-of-concept, not a shipped
  display product.

## Why these two are better prior art than a projection/video-art reference

Both are (a) **physically grounded in wave/field mechanics directly
relevant to a "hard light" claim** — standing acoustic waves and
sub-wavelength optical phase/polarization control, respectively — and
(b) **peer-reviewed, independently reproducible publications**, rather
than an artist's own characterization of a software practice. A "hard
light" display claim from this program must be checked against this kind
of source, not against generative video/projection art, which (as the
prior version of this review correctly noted before being removed) is a
different engineering problem — a 2D rendered or projected representation
of a 3D scene, not a physical reconstruction of a light field or a trapped
physical point occupying real 3D space.

## Honest alignment check against Unitary Manifold physics

This program's own `BRAIDED_SOUND_SPEED = 12/37` constant
(`src/core/*` — the (5,7) braid-resonance sound speed used in this
repository's hardgate cosmological-perturbation derivations) and the
acoustic-trap display's underlying physics (a standing acoustic wave field
used to localize and move a point in space) both involve **standing-wave
resonance phenomena**, and nothing more specific than that. Stated
explicitly so it is not later overstated: **this is a shared-vocabulary
observation about the physics of standing waves in general, not a claim
that the MATD's acoustic-trap mechanism is derived from, equivalent to, or
evidence for this repository's (5,7,74) braided-winding cosmology, or that
the cosmological braided sound speed has any numerical, causal, or
mechanistic relationship to room-temperature ultrasonic trapping physics.**
The two phenomena operate at entirely different physical scales, media,
and governing equations (cosmological scalar-field perturbation theory
vs. classical acoustics in air). The honest, bounded value of the
connection is pedagogical/thematic only: both this program's physics work
and a genuinely novel display technology are, at bottom, exercises in
exploiting real wave-interference and resonance structure rather than
treating "light" or "sound" as a single undifferentiated substance — a
framing consistent with this program's broader "gradient of the bulk"
orientation, not a derived physical result.

## What could not be verified in this pass (stated honestly)

- Full technical detail beyond what is available in the cited
  abstracts/summaries (e.g. the complete transducer-array driver
  electronics for MATD, or the full fabrication process for the
  metasurface papers) was not independently re-derived or confirmed here;
  readers who need implementation-level detail should go to the primary
  sources directly.
- No attempt was made in this pass to survey the full breadth of the
  acoustic-levitation-display or metasurface-holography literature beyond
  these specific, representative, peer-reviewed examples; this is a
  prior-art grounding pass, not an exhaustive literature review.

## Why this review is useful to `AZ-HARDWARE/07-HARDLIGHT-AND-LIGHTING-CONTROL/`

Both reviewed technologies confirm that genuine progress in this field is
happening through **specific, named physical mechanisms** (acoustic
radiation-pressure trapping; sub-wavelength metasurface phase/polarization
control) attacking **specific, named bottlenecks** (single-point scan-rate
limits; the space-bandwidth product). That is the correct bar for this
program's own `04-grounded-near-term-path-and-roadmap.md` to be measured
against, and the correct standard this folder's near-term, honestly-scoped
generative-lighting-control proposal in
`03-lighting-control-grounded-applications.md` explicitly does **not**
claim to meet.

## Systems Engineering Summary

Not applicable — this file is an external prior-art review, not a device
track with its own requirements/interfaces/risk register. Its findings
feed into `03-lighting-control-grounded-applications.md` and
`04-grounded-near-term-path-and-roadmap.md`, which do carry Systems
Engineering Summaries.
