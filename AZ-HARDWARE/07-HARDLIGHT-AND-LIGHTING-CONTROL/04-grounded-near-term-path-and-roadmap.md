# Grounded Near-Term Path and Roadmap

**Status:** TRL 0–2, staged. Phase 0 is the only phase proposed to start
immediately.

## Directly answering the premise: is there a genuinely novel path here?

The user's framing — "currently solutions are NOT novel, ours are" — is
tested here against the evidence gathered in
`01-external-prior-art-review-acoustic-and-metasurface-displays.md` and
`02-why-holographic-and-volumetric-displays-have-failed.md`, rather than
simply asserted.

**Honest finding:** no path reviewed in this pass shows AxiomZero (or
anyone else found in this research pass) close to solving the three
structural bottlenecks of true volumetric/holographic display (space-
bandwidth product, coherent-illumination speckle, and the compute/
data-rate cost of real-time 3D light-field calculation). The acoustic-trap
display and metasurface-holography prior art reviewed in
`01-external-prior-art-review-acoustic-and-metasurface-displays.md` are
real, peer-reviewed attempts at exactly these bottlenecks, and neither has
fully solved them either (see that file's "known limits" notes). Claiming
otherwise here would repeat exactly the confabulation pattern this program
exists to prevent (the same pattern already flagged in
`03-COMPUTATIONAL-CHIPS/what-doesnt-work-and-why.md`).

**What genuinely is a defensible, different niche:** combining (a) a
real-time, data-driven **generative mapping layer** with (b) **physical,
standard lighting-control hardware** (DMX/Art-Net/addressable LED) driven
directly by live telemetry from this program's own real instruments —
rather than from an abstract/artistic data source. This specific
combination (own-bench-telemetry → generative mapping → physical lighting
hardware, built for both documentary production and lab status monitoring)
was not found described this way in the sources reviewed in this pass. This
is stated as "not found in this specific combination during this research
pass," which is a narrower and more honest claim than "novel" — a wider
literature/patent search would be needed before claiming true novelty, and
none is claimed here.

## TRL-staged roadmap

| Phase | TRL target | Scope | Gate to next phase |
|---|---|---|---|
| **Phase 0** | TRL 1–2 | Software prototype: a small addressable-LED matrix (e.g. an 8×8 or 16×16 WS2812B panel) driven by a documented mapping function from one real telemetry source (e.g. a logged temperature channel from an existing device track, or synthetic test data clearly labeled as synthetic during development) | Mapping function is documented (LITE-R2) and the system runs stably for a defined test period without a custom PCB |
| **Phase 1** | TRL 2–3 | Physical rig for `AOS/` production use (Use Case A): a small DMX/Art-Net-controlled fixture set with the generative-cue layer integrated into the actual production's cue sheet / timecode workflow | A real production session (rehearsal or shoot day) actually uses the rig and the result is documented (what worked, what did not) |
| **Phase 2** | TRL 1 (research literacy only, not a product claim) | A bounded, explicitly-scoped literature/technique study of structured-light and swept-volume techniques (building directly on `02-why-holographic-and-volumetric-displays-have-failed.md`'s review) to maintain genuine technical literacy in the field — explicitly **not** proposed as leading to a competing holographic product in this roadmap | N/A — this phase is a standing literacy practice, not a build, and has no completion gate |

Phase 2 exists so that this program keeps the review in
`02-why-holographic-and-volumetric-displays-have-failed.md` current (the
field is active — e.g. the metasurface-based 3D vectorial holography work
and the GPU/CGH-based 240 Hz real-time wavefront-reconstruction work both
found in this same research pass are recent, ongoing lines of real
research) rather than treating that review as a one-time, now-frozen
conclusion.

## Systems Engineering Summary (roadmap-level)

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| ROAD-R1 | Phase 0 does not proceed to Phase 1 until the mapping-function documentation requirement (LITE-R2) is actually satisfied, not just planned | Prevents scope creep into a physical production rig before the software layer is honest and stable | Inspection |
| ROAD-R2 | Phase 2's literature-literacy scope is explicitly bounded (time-boxed review, not an open-ended R&D claim) each time it is revisited | Prevents Phase 2 from quietly becoming an implied "we are working on solving holography" claim | Inspection |

**Interfaces**

- Phase 0 → Phase 1: the documented mapping-function software becomes the
  cue-layer input to the production lighting console (via DMX/Art-Net),
  not a wholesale rebuild.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| ROAD-RISK1 | "Novel" claim drifting from this file's careful "not found in this combination during this pass" scoping toward an unqualified novelty claim in later summaries/outreach material | M | M (credibility risk, same pattern already flagged for the computational-chips track's drafted outreach letter) | Any future external-facing summary of this folder must link back to this file's exact wording rather than restate it loosely |
| ROAD-RISK2 | Phase 2 review becoming stale as the holographic-display field continues to publish (confirmed active in this same research pass) | M | L (reduced relevance, not a safety/credibility risk) | Revisit `02-why-holographic-and-volumetric-displays-have-failed.md` on a defined interval (e.g. annually) rather than treating it as permanently closed |

## What this roadmap is explicitly not claiming

Not a claim that Phase 2 will ever produce a competing holographic/
volumetric display product. Not a claim that Phase 0/1's generative
lighting system is itself a form of "hard light" in the volumetric-display
sense — it is standard physical lighting hardware driven by a generative
software layer, a genuinely different and much more tractable product.
