# Why Holographic and Volumetric Displays Have Failed (Real Physics and Engineering Bottlenecks)

**Status:** Prior-art/failure-mode survey, cited to real sources retrieved
in this research pass. This is the honest technical floor that any future
"hard light" or holographic claim from this program must be checked
against before being written down.

## Two different technology families, both reviewed here

1. **True wavefront-reconstruction holographic displays** — attempt to
   physically reconstruct the actual light wavefront of a 3D scene using
   optical interference and diffraction (typically via a spatial light
   modulator, SLM), so that natural depth cues (accommodation and
   vergence) are reproduced rather than faked.
2. **Volumetric (swept-volume) displays** — physically scan/sweep a
   display surface or illuminated point through real 3D space fast enough
   that the human eye integrates it into an apparent solid 3D image (true
   voxels — volumetric pixels — occupying real points in physical space).

Both are reviewed because both are commonly (and loosely) grouped under
"holographic"/"hard light" in popular usage, and both have real, distinct,
well-documented failure modes.

## True holographic displays — the space-bandwidth product problem

A peer-reviewed review (summarized via EurekAlert, "What's holding back
true holographic 3D displays?") identifies the core, unresolved physical
trade-off:

- Reproducing a detailed 3D scene "requires enormous amounts of optical
  information." The review uses the **space-bandwidth product** — the
  fundamental relationship between spatial resolution and field of view —
  to describe this: increasing both spatial detail and viewing angle
  simultaneously requires processing and modulating substantially more
  optical information, while "the relatively large pixel pitch of
  conventional spatial light modulators limits diffraction angles."
  **In plain terms: current SLM hardware cannot deliver both a wide
  viewing angle and high image detail at the same time** — this is a
  physical, not merely an engineering-maturity, limitation of current SLM
  pixel pitch versus the wavelength of visible light.
- **Coherent-illumination speckle noise**: holographic systems generally
  require coherent (laser) illumination, which produces granular speckle
  patterns degrading image clarity — an intrinsic consequence of coherent
  light interference, not a solvable firmware bug.
- **Computational cost**: a separate EurekAlert summary ("The future of 3D
  display and the emergence of holographic television") cites concrete,
  real figures for full holographic television: on the order of
  **6.6 × 10¹⁵ FLOPS** for the hologram calculation, **3 × 10¹⁵ bits/second**
  of data rate, and **1.6 × 10¹² phase pixels** — "the task has been
  daunting," in the review's own words. These are not AxiomZero estimates;
  they are the external review's own cited figures, reproduced here as a
  sense of scale for why this problem has resisted brute-force solutions
  for decades.
- The same review states plainly that **all alternative 3D-display
  technologies** — autostereoscopy, light-field displays, and volumetric
  displays — "suffer from trade-offs that limit 3D rendering" relative to
  true holographic reconstruction; i.e., no currently reviewed alternative
  technology class avoids this trade-off space entirely, each makes a
  different compromise.

## Volumetric (swept-volume) displays — the real, working-but-limited case

**Voxon** (Voxon Photonics; device: Voxiebox), reviewed via a Laser Focus
World technical article, is a real, working, commercially available
swept-surface volumetric display — genuinely a "hologram that floats in
the darkness," viewable from any angle with no glasses or headset, built
by co-inventors Will Tamblyn and Gavin Smith. Its documented specifications
and trade-offs:

- Resolution around **1000 × 1000 × 200 voxels** (X, Y, Z) — a real,
  substantial resolution, measured in voxels (volumetric pixels, cubes of
  light) rather than 2D pixels.
- **The explicit, documented color/frame-rate trade-off**: "where a
  regular projector can manage 60 fps with 16 million colors, VOXON's
  projector works at thousands of frames per second with only a few
  colors" — the extreme frame rate needed to sweep a volume fast enough
  for persistence-of-vision is bought at the direct cost of color depth.
  The article notes VOXON was, as of its publication, experimenting with
  multiple projectors specifically to compensate for this shortfall — i.e.
  this is a real, acknowledged, still-open trade-off in the leading
  commercial example of this display class, not a solved problem.
- A separate commercial listing (Novotechnik newsletter, describing a
  similar swept/volumetric unit, "VX1") independently confirms the
  **same order-of-magnitude resolution figure** (200 million voxels,
  1,000 × 1,000 × 200) for this display class, supporting that this is a
  characteristic limit of the swept-volume approach generally rather than
  one company's specific shortfall.

## Summary of the real, shared bottleneck pattern

Every technology reviewed here hits one or more of the same three physical
walls: **(1)** the space-bandwidth product trade-off between field of view
and resolution in diffractive/SLM-based systems, **(2)** the extreme
computation/data-rate cost of calculating a true 3D light field in real
time, and **(3)** a forced trade-off between temporal resolution (frame
rate, needed for swept-volume persistence of vision) and either color
depth or spatial resolution. None of these are "nobody has tried hard
enough" problems — they are structural trade-offs rooted in optics
(diffraction, coherence) and information theory (bandwidth), independently
confirmed across multiple, unrelated review sources and a real shipping
commercial product.

## What this means for this program's own ambitions

Any future AxiomZero claim to have solved, or be close to solving, true
volumetric/holographic 3D display must explicitly state which of these
three walls it addresses and how, with a citation — not merely propose
better software or a clever enclosure. `04-grounded-near-term-path-and-
roadmap.md` deliberately does **not** attempt to solve any of these three
walls; it proposes a different, honestly-scoped product category instead.
