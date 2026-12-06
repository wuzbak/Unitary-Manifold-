# Device Track 04 — CMB Birefringence Precursor and Partnership Path

**Status:** Monitoring/partnership track. No instrument is proposed.

## What this track is

The honest hardware-adjacent handling of the repository's birefringence
prediction (β ∈ {≈0.273°, ≈0.331°} canonical / {≈0.290°, ≈0.351°} derived).
**AxiomZero cannot build a CMB polarimeter that competes with LiteBIRD** —
LiteBIRD is a satellite mission; a benchtop instrument is not a comparable
measurement. This track's content is therefore monitoring, literature
tracking, and (if ever possible) a citation/partnership relationship, not a
competing physical build.

## Near-term step

Maintain `3-FALSIFICATION/OBSERVATION_TRACKER.md`-style tracking of LiteBIRD
collaboration publications and mission timeline updates, and be ready to
compare the repo's β prediction against real published data the day it is
released (~2032 target per `STATUS.md`).

## What this track is explicitly not claiming

- Not a claim that AxiomZero will build, fund, or contribute hardware to
  LiteBIRD or any other CMB polarimetry mission.
- Not a claim that any benchtop birefringence measurement is a valid
  precursor to or substitute for a satellite-scale CMB measurement.

## Dependencies and gates

None beyond ongoing literature monitoring; this track has no procurement
gate because no procurement is proposed.

## Systems Engineering Summary

Per `00-FOUNDATIONS/systems-engineering-standards.md`. Reduced form, since
this track has no hardware deliverable.

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| TRK-04-R1 | LiteBIRD-related publications are logged within a stated review cadence (e.g. quarterly) | Keeps monitoring active rather than aspirational | Inspection (log entries with dates) |
| TRK-04-R2 | Any comparison of published LiteBIRD data to this repo's β prediction states the published measurement's own uncertainty alongside the prediction | Prevents overclaiming precision | Analysis |

**Interfaces**

- Data only: external publication → AxiomZero tracking log (format
  matching `3-FALSIFICATION/OBSERVATION_TRACKER.md` conventions).

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| TRK-04-RISK1 | Monitoring lapses over the long (~2032) timeline | M | M | Fixed review cadence with a dated log, not an informal "watch for it" |

## Safety

Not applicable — no physical build.
