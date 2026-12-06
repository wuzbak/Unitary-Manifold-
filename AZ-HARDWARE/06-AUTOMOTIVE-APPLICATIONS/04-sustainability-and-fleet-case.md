# Sustainability and Fleet Case

**Status:** Evidence-and-argument document; no claim of AxiomZero-specific
measured data on the anchor vehicle's lifecycle carbon or cost.

## Right-to-repair and data-access law (real, cited)

The **Massachusetts Motor Vehicle Right to Repair Act**, as amended by the
2020 ballot initiative (Massachusetts Session Laws, Acts of 2020, Chapter
386), is a real, currently-cited piece of state law requiring:

- vehicle manufacturers to provide owners and independent repair facilities
  expanded access to **telematics system data** ("mechanical data" — any
  vehicle-specific diagnostic/repair/maintenance-relevant data generated,
  stored, or transmitted by the vehicle),
- that access via a mobile-based application, with read/write capability
  for maintenance, diagnostic, and repair purposes, upon the owner's
  authorization,
- civil remedies (treble damages or $10,000, whichever is greater) for a
  manufacturer's denial of access.

**Relevance here:** this law establishes that owner-authorized access to a
vehicle's own diagnostic data is a real, legally recognized right in at
least one US jurisdiction, which is the same underlying principle (owner
right to instrument and understand owned equipment) already used to
justify `05-LEGACY-HARDWARE-RESTORATION/`'s restoration program. It is
cited here as legal/policy context, not as a claim that this specific law
applies in every jurisdiction AxiomZero operates in — `[VERIFY]` local
jurisdiction before relying on it for a specific access dispute.

## Lifecycle-carbon and service-life extension (same citation already used in `05-LEGACY-HARDWARE-RESTORATION/`)

The *CarbonSim* lifecycle-carbon modeling paper (arXiv:2606.06438, 2026,
already cited in
`05-LEGACY-HARDWARE-RESTORATION/04-sustainability-case-and-metrics.md`)
establishes that embodied/manufacturing carbon is front-loaded, and that
extending a device's service life from roughly 3 to 6 years can roughly
halve its annual embodied-carbon contribution. That paper's modeling was
performed for electronics/compute hardware, not vehicles specifically —
this file does not claim the exact numeric result transfers to automotive
manufacturing, but the front-loaded-embodied-carbon structural argument
(a vehicle's manufacturing emissions are overwhelmingly a one-time cost,
paid regardless of how many more years it is driven) is a standard,
independently well-established finding in vehicle lifecycle-assessment
literature generally, and is consistent with, not contradicted by, the
electronics-specific numbers cited elsewhere in this program.

**What this section deliberately does not claim:** no AxiomZero-specific
lifecycle-carbon accounting has been performed for the anchor vehicle
specifically (no bill of materials, no replacement-vehicle comparison, no
actual annual mileage/fuel-consumption data has been logged yet — that is
exactly what `02-fleet-diagnostics-and-sensor-retrofit.md`'s telemetry
layer would start to produce real data for).

## Heavy-duty platform as genuine operational/resilience value

A 3/4-ton, 4WD, V8 platform with a documented 2,526–2,828 lb payload
capacity (file 01) has real, mundane operational value independent of any
sustainability argument: load-hauling for restoration-program equipment
transport (tying directly to `05-LEGACY-HARDWARE-RESTORATION/`'s
acquisition-and-transport needs for legacy lab/telecom equipment), and
basic mobility resilience during grid or fuel-supply disruption events.
This is stated as ordinary engineering value, not a differentiated claim —
heavy-duty trucks are not unique to AxiomZero, and no original research
claim is made in this paragraph.

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| SUST-R1 | Any future sustainability claim about this vehicle is backed by the telemetry data produced in file 02, not by assumption | Prevents the exact "unverified sustainability number" pattern already flagged as a risk elsewhere in this program | Inspection (data log review before any claim is published) |
| SUST-R2 | Right-to-repair citations used for any future jurisdiction-specific claim are re-verified against that jurisdiction's actual current law, not assumed to generalize from Massachusetts | State right-to-repair law varies significantly by jurisdiction | Inspection |

**Interfaces**

- Data: `02-fleet-diagnostics-and-sensor-retrofit.md`'s telemetry log →
  (future) lifecycle/cost analysis — not yet implemented.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| SUST-RISK1 | Overgeneralizing the CarbonSim electronics-specific numeric result to vehicles without caveat | M | M (credibility risk if challenged) | This file's explicit caveat above; any future document citing this one must preserve the caveat |

## What this file is explicitly not claiming

Not a claim that keeping this specific 2006 vehicle in service is
objectively more sustainable than replacing it with a newer or electric
vehicle in every respect (fuel economy, tailpipe emissions per mile, and
embodied-carbon trade-offs all depend on actual usage data not yet
collected). This file documents the right-to-repair and embodied-carbon
*arguments* that exist in the literature and policy landscape, honestly
scoped, not a completed lifecycle comparison.
