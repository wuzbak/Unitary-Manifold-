# Bridges to Next-Gen Hardware

This file states, honestly, how each device track could eventually connect
to a genuinely next-generation hardware capability, and what has to be true
before that connection is more than aspiration.

## Bridge 1 — Cloud quantum hardware to eventual dedicated qubit coupling hardware

Today: `kk_vqe.py` runs as a classical simulation. Near-term: the same
ansatz runs on a shared cloud QPU (Phase 1 of the roadmap). The bridge to
genuinely dedicated hardware (a coupling element designed around the (5,7)
braid specifically) requires, in order: (a) a cloud-QPU result that shows
something a generic ansatz would not show, (b) an institutional
partnership with an actual qubit-fabrication group, because no part of
this program currently has cleanroom or cryostat-fabrication access. There
is no shortcut around step (b); no document in this folder should imply
otherwise.

## Bridge 2 — Classical photonics bench to specialized polariton hardware

A standard OAM optics bench (Track 02's near-term starting point) can
validate the *classical, well-established optics* of vortex beams. The
bridge to anything actually testing polariton (light-matter quasiparticle)
physics requires a semiconductor microcavity sample, which requires either
a university partnership or purchasing a pre-fabricated sample from a
research-grade vendor — this is a materials-growth capability this program
does not have and is not attempting to build independently.

## Bridge 3 — Calorimetry rig to a credible, citable negative or positive result

The single most achievable "real hardware" outcome in this entire folder:
a properly blinded, properly calibrated calorimetry run against the
existing COP-falsifier framework, with a result (null or positive) honestly
reported either way. This requires no breakthrough technology — only
careful, standard calorimetry practice and the existing admissibility/
thermal-runaway safety tooling already in `8-SAFETY/`.

## Bridge 4 — Monitoring to eventual LiteBIRD-era engagement

No bridge to a competing instrument exists or is proposed. The honest bridge
is intellectual/citation engagement: tracking LiteBIRD publications,
maintaining `3-FALSIFICATION/OBSERVATION_TRACKER.md`-style records, and
being ready to compare the repo's β prediction against real data the day
it is published — not building a telescope.

## Bridge 5 — Materials screening software to real sample characterization

Product 30's screening heuristics produce a candidate list; the bridge to
real hardware is simply running a small number of those candidates through
standard characterization equipment (Track 05) and reporting whether the
heuristic predicted anything the characterization confirms. This is the
most mechanically simple bridge in the folder — software output to lab
measurement — but still requires real equipment time, not just more
simulation.

## Bridge 6 — Computational-chips literature to an eventual fabrication partnership

Explicitly the longest and least certain bridge in this folder. Per
`03-COMPUTATIONAL-CHIPS/grounded-concept-and-near-term-path.md`, this stays
at TRL 1 (literature survey, NoC simulation, existing-software-to-cloud-QPU
bridging only) until a real fabrication partner is engaged. No internal
roadmap item in this file assumes that partnership will happen on any
particular timeline.
