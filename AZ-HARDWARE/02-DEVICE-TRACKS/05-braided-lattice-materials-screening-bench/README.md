# Device Track 05 — Braided-Lattice Materials Screening Bench

**Status:** TRL 1–2 planning. No bench has been built.

## What this track is

The physical-hardware extension of `12-AZ-IP/30-az-materials-screening-
engine` (Product 30): taking its software-screened candidate material list
(screened against the repo's braided-geometry heuristics) and running a
small number of those candidates through standard, real materials
characterization.

## Near-term step

Four-point-probe resistivity measurement and (where affordable as paid
core-facility time) basic XRD characterization of a small number of
Product-30-screened candidate samples, with results reported honestly
against the software's prediction — including if the heuristic predicted
nothing the characterization confirms.

## What this track is explicitly not claiming

- Not a claim that Product 30's screening heuristics have been validated
  against any real material sample yet.
- Not a claim that any specific material has been shown to exhibit
  braided-geometry-related physical properties.

## Dependencies and gates

Depends on Product 30 producing an actual candidate list and on access to
basic characterization equipment (university core facility or owned
four-point probe).

## Systems Engineering Summary

Per `00-FOUNDATIONS/systems-engineering-standards.md`.

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| TRK-05-R1 | Candidate samples are sourced/prepared with a documented provenance (supplier, batch, prep method) | Materials measurements are meaningless without sample provenance | Inspection (sample log) |
| TRK-05-R2 | Four-point-probe measurement uncertainty is stated alongside every resistivity result | A number without uncertainty cannot be compared to Product 30's prediction | Test |
| TRK-05-R3 | Comparison between Product 30's prediction and the measured result is reported regardless of agreement | Prevents selective reporting | Inspection |

**Interfaces**

- Physical: candidate sample → four-point probe fixture → data acquisition
  (specific probe spacing/fixture `[INTERFACE TBD]` until equipment access
  is confirmed).
- Data: Product 30 candidate list (software) → sample procurement list
  (manual, human-reviewed step, not automated).

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| TRK-05-RISK1 | Core-facility access cost/scheduling | M | M | Scope to the minimum sample count needed for a meaningful comparison before booking time |
| TRK-05-RISK2 | Fine-powder/annealing-dust handling | M | M | Standard materials-lab PPE and fume handling per `00-FOUNDATIONS/safety-dual-use-and-export-awareness.md` |

## Safety

Standard materials-lab practice (fine-powder handling, furnace/annealing
heat, general lab PPE); link
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`.
