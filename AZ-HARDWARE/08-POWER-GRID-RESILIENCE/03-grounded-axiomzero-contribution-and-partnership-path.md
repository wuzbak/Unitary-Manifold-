# Grounded AxiomZero Contribution and Partnership Path

**Status:** TRL 0–1 planning, explicitly modeled on the precedent already
set by `02-DEVICE-TRACKS/04-cmb-birefringence-precursor-and-partnership-
path/README.md` — the honest response when the competing/complementary
infrastructure is large, regulated, and institutionally owned is literacy,
small-scale demonstration, and a partnership path, not a competing build.

## Why this is the right pattern to reuse

The CMB-birefringence track already establishes this program's precedent
for exactly this situation: AxiomZero "cannot build a CMB polarimeter that
competes with LiteBIRD," so the honest contribution there is
"instrumentation literacy and a partnership/monitoring path, not a
competing physical build" (per `00-FOUNDATIONS/grounding-sources-and-
anchors.md`'s own summary of that track). The same structure applies here:
AxiomZero cannot build or operate competing grid infrastructure against
AEP Ohio's DACR program or any other utility's ADMS deployment — the
honest contribution is bounded literacy, a small demonstration, and a
real materials-screening relevance link.

## Contribution 1 — small-scale, non-grid-connected monitoring demonstration

A benchtop or small-installation demonstration of the **concepts**
underlying synchrophasor-style wide-area monitoring — GPS/NTP-
time-synchronized measurement of a small number of local AC voltage/
frequency channels, logged and compared for phase/frequency drift — built
entirely on **isolated, non-grid-connected test circuits** (e.g. a bench
power supply or isolation transformer, never a live utility connection).
This is a literacy/demonstration project only: it does not interconnect
with, monitor, or in any way touch actual utility grid infrastructure, and
does not claim PMU-grade accuracy or any formal NASPInet compliance.

## Contribution 2 — materials-screening relevance (real, bounded link to existing AxiomZero software)

Grid hardware (conductors, insulators, transformer core/winding materials,
switchgear contacts) is a real materials-engineering domain. Where
`12-AZ-IP/30-az-materials-screening-engine/` (Product 30, already an
existing AZ-HARDWARE anchor per `02-DEVICE-TRACKS/05-braided-lattice-
materials-screening-bench/`) produces a candidate-material list for other
reasons, this folder's only proposed contribution is to **note, not claim
to have executed**, that grid-hardware material properties (conductivity,
thermal cycling endurance, corrosion resistance) are a real, external
screening target category that could someday be compared against, exactly
as `05-braided-lattice-materials-screening-bench/README.md` already states
results must be "reported honestly against the software's prediction —
including if the heuristic predicted nothing the characterization
confirms." No such comparison has been run for grid-hardware materials in
this pass.

## Contribution 3 — a genuine, real, non-regulated-infrastructure resilience action: amateur radio and legacy equipment literacy

Per `05-LEGACY-HARDWARE-RESTORATION/01-analog-era-restoration-and-reuse.md`'s
use case 5, amateur ("ham") radio's value as infrastructure-independent
emergency communication is "well-established and does not need this
repository's physics to justify it." This is the one area where AxiomZero
already has a real, standing, non-regulated-infrastructure resilience
contribution relevant to a grid-outage scenario (communication continuity
during an outage, independent of the grid itself) — stated here as a
cross-reference, not a new claim.

## Partnership path (modeled on the CMB track's structure)

Exactly as the CMB track frames a monitoring/partnership relationship with
LiteBIRD rather than a competing build, this folder frames a **future,
unscheduled, and currently unsolicited** possibility of literacy exchange
or small-scale collaboration with a utility's grid-modernization program
(e.g. a gridSMART-style initiative) — explicitly not an existing
relationship, not a pitch, and not a claim of any contact having been made.

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| GRIDAZ-R1 | The Contribution-1 demonstration circuit is verified isolated from any utility connection (e.g. via an isolation transformer and a documented continuity/isolation check) before any measurement is taken | Absolute prerequisite — a monitoring demonstration must never be confused with, or accidentally become, a real grid interconnection | Test (isolation verification) |
| GRIDAZ-R2 | Any future claim of utility contact, partnership, or data-sharing is only written here after it has actually occurred, with a citable record | Matches this program's "no fabricated status" rule (GRID-R2) | Inspection |

**Interfaces**

- Contribution 1: isolated bench AC source → local voltage/frequency
  sensing (e.g. a GPS/NTP-disciplined microcontroller ADC channel,
  `[DESIGN TBD]`) → logged comparison, generalized from the same
  Product-28 logging pattern used in `06-AUTOMOTIVE-APPLICATIONS/02-fleet-
  diagnostics-and-sensor-retrofit.md`.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| GRIDAZ-RISK1 | Accidental connection of a "demonstration" circuit to an energized utility-fed circuit | L (if GRID-R1/GRIDAZ-R1 followed) | H (electrical safety hazard) | GRIDAZ-R1's mandatory isolation verification; link `00-FOUNDATIONS/safety-dual-use-and-export-awareness.md` for any mains-voltage bench work |
| GRIDAZ-RISK2 | Overstating Contribution 1's demonstration as if it were utility-grade PMU/synchrophasor equipment | M | M (credibility risk) | Explicit "does not claim PMU-grade accuracy or formal NASPInet compliance" language preserved in any downstream summary |

## What this file is explicitly not claiming

Not a claim that AxiomZero has, or is near having, any operational role in
North American grid self-healing or resilience infrastructure. Not a claim
of any actual utility contact, partnership, data access, or pilot program.
Every "contribution" above is either (a) a bounded, non-grid-connected
demonstration, (b) a noted-but-unexecuted future materials-screening
comparison, or (c) a cross-reference to an already-real, already-documented
piece of this program (amateur radio literacy).
