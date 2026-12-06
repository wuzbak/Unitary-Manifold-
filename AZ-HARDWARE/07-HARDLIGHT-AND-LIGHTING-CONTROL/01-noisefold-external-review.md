# NoiseFold — External Review (Cory Metcalf and David Stout)

**Status:** External-prior-art review, sourced from independently retrieved
search-engine snippets of NoiseFold's own artist statement (their own site,
`noisefold.com`, and a third-party art-market listing on Artsy). A direct
full-page fetch of `noisefold.com` failed during this research pass
(DNS/network-resolution error) — this review is scoped to what the
retrieved snippets actually say, and does not claim fuller knowledge of
their technical implementation than that.

## What is verified (directly quoted/paraphrased from their own statement)

- NoiseFold is the collaborative identity of **Cory Metcalf and David
  Stout**, who "began our creative conversation in New Mexico in 2003" and
  "launched ourselves at the International Festival d'Art Video in
  Casablanca, Morocco in the spring of 2006," premiering their "first
  evening length work under our collective identity as NoiseFold."
- They describe using "our own custom designed real-time performance
  software" to "generate novel 3D visual forms through hybrid processes,
  bending geometric coordinates and folding multiple data streams back on
  themselves."
- Their own description of the name: "NoiseFold, in a word, amalgamates
  adjective, noun and verb" — referencing noise music's "loud, near
  unbearable volumes, radical explorations of extreme frequencies,
  disjunctive ruptures, glitches and wall of sound dynamics," applied to
  "complex digital signal processing to create visual-music performances,
  installations and films," and extended toward "the potential of
  artificial life as an artistic field of play."

## What this establishes

NoiseFold is a **real, independently verifiable, generative real-time
visual-art practice**: custom software generating procedural 3D forms
("folding multiple data streams back on themselves"), performed and
exhibited as video/projection-based audiovisual work (performances,
installations, films) since the mid-2000s. This is a genuine, citable body
of creative-technical work in the digital-signal-processing-driven
generative-visuals tradition.

## What this does NOT establish (the distinction this review exists to make)

The user's request names this alongside "holographic attempts" and "hard
light" under one umbrella — this review's central finding is that these
are **different technology categories**, and conflating them would itself
be a confabulation this program exists to avoid:

- **NoiseFold's own description is of software and performance/projection
  practice** ("real-time performance software," "visual-music
  performances, installations and films") — it describes a *generative
  content and signal-processing method*, not a volumetric or holographic
  *optical hardware* technology. Nothing in the retrieved snippets claims
  NoiseFold builds or uses true volumetric/holographic display hardware
  (no mention of spatial light modulators, swept-volume mechanisms,
  light-field optics, or any of the hardware classes reviewed in
  `02-why-holographic-and-volumetric-displays-have-failed.md`).
- Their generative forms are described as rendered/projected — standard
  video/projection output is a 2D representation of a computationally
  generated 3D scene (exactly as any modern 3D-rendering software produces
  a 2D frame for a 2D screen or projector), not a physical reconstruction
  of a light field occupying real 3D space. This is the single most
  important technical distinction in this entire review: **a 3D-looking
  rendered image on a 2D screen or projection surface is not the same
  engineering problem as a true volumetric or holographic display**, and
  nothing retrieved in this pass indicates NoiseFold claims otherwise about
  their own work.

## What could not be verified in this pass (stated honestly)

- The specific software architecture, programming language/framework, or
  real-time rendering pipeline NoiseFold actually uses was not available in
  the retrieved snippets and was not independently confirmed.
- Whether NoiseFold has, in any later work beyond what was retrieved here,
  used projection-mapping onto physical 3D objects (a real, different, and
  well-established technique — structured light projected onto a physical
  surface to create a quasi-3D illusion, distinct from both flat projection
  and true volumetric display) was not confirmed either way in this pass.
  If this program later wants to characterize that possibility, it should
  be verified directly (ideally against a working `noisefold.com` fetch
  or a direct, dated technical interview/paper) before being stated as
  fact.

## Why this review is useful to `AZ-HARDWARE/07-HARDLIGHT-AND-LIGHTING-CONTROL/`

NoiseFold's actual, verified practice — real-time generative visual
software driven by "folding multiple data streams back on themselves" — is
a genuinely useful **conceptual and software-architecture reference point**
for `03-lighting-control-grounded-applications.md`'s proposed
telemetry-driven generative lighting system, which is explicitly a
*software-driven generative visual system controlling physical lighting
hardware in real time*, in the same generative-visuals tradition. This
folder borrows that conceptual lineage honestly (same category: real-time
generative signal-driven visual output) while being explicit that it is a
different concrete technology (physical addressable lighting hardware
driven by sensor telemetry, not projection/video art), and makes no claim
of affiliation with, endorsement by, or technical equivalence to
NoiseFold's own work.

## Systems Engineering Summary

Not applicable — this file is an external prior-art review, not a device
track with its own requirements/interfaces/risk register. Its findings feed
into `03-lighting-control-grounded-applications.md` and
`04-grounded-near-term-path-and-roadmap.md`, which do carry Systems
Engineering Summaries.
