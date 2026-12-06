# Sustainability Case and Metrics

**Status:** Literature-grounded case statement. Every figure below was
independently verified by web lookup during this session; none are
AxiomZero-estimated.

## E-waste scale (why this matters at all)

Per the UNITAR/ITU *Global E-waste Monitor 2024*:

- A record **62 million tonnes (Mt)** of electronic waste was generated
  worldwide in 2022 — up 82% from 2010 — on track to reach **82 Mt by
  2030**.
- Only about **22%** of small IT and telecommunications equipment
  (laptops, routers, test gear in this general weight/size class) has a
  documented collection and recycling rate; the rest is unaccounted for
  in formal recycling streams.
- Just **1%** of rare-earth-element demand is currently met by e-waste
  recycling, despite e-waste containing substantial recoverable
  strategic-material value.

**Implication for this program:** every instrument restored and returned
to active use is one unit that does not enter this stream, with a real,
documented (not estimated) disposal-avoidance benefit.

## Embodied carbon of replacement vs. extension

A 2026 lifecycle-carbon modeling study (*CarbonSim*, arXiv:2606.06438)
quantifies a point directly relevant to this program: **manufacturing
emissions ("embodied carbon") are front-loaded at a device's creation**,
and extending a device's operational life reduces the *annualized* share
of that embodied-carbon cost. The study's own headline finding: extending
a server's life from three years to six years can roughly **halve its
annual embodied-carbon contribution**, often outweighing the operational-
efficiency gains of a newer replacement — particularly in electricity
grids that are already relatively clean, where the newer device's
efficiency advantage has less to offset against.

**Implication for this program:** restoration/extension of existing
hardware is not merely a cost-saving measure; it is independently
justifiable on a lifecycle-carbon basis for the specific use cases in this
folder (bench test equipment, instrument controllers, safety interlocks)
that do not require cutting-edge performance to do their job.

**Caveat, stated honestly:** this is a general lifecycle-engineering
result about computing hardware broadly, not a measurement of any
specific instrument restored under this program. AxiomZero has not
performed its own embodied-carbon accounting for any specific restored
unit; the general result is cited as the grounded rationale for the
program's existence, not as a claimed per-unit carbon-savings figure.

## Right-to-repair legal and policy landscape

As of 2024–2025, multiple U.S. states (California, Colorado, Minnesota,
New York, Massachusetts, Oregon) have enacted comprehensive "right to
repair" laws requiring manufacturers to provide parts, tools, and
documentation for consumer-electronics and (in some states) agricultural
and industrial equipment repair — for example, California's law requires
up to **seven years** of repair-resource availability for devices costing
more than $100. Oregon's 2025 law additionally bans "parts pairing"
(software-enforced refusal to recognize genuine replacement parts).

**Implication for this program:** restoration and independent repair of
legacy hardware is an increasingly legally protected and legislatively
prioritized activity, not a fringe practice — this program is aligned
with a real, active, bipartisan-supported policy trend, independent of
any AxiomZero-specific framing.

## Resilience case

Equipment restored under this program (amateur radio gear, PLC-based
safety interlocks, independently calibrated test instruments) does not
depend on cloud connectivity, vendor subscription services, or continued
manufacturer existence to keep functioning — a real, stated resilience
property distinct from its cost or carbon benefits, directly relevant to
AxiomZero's stated interest in hardware "for the uncertain future."

## What this file deliberately does not claim

No specific numeric carbon-savings or cost-savings figure is claimed for
any individual restoration project in this program; the cited figures
above are general, independently sourced context, not per-unit
calculations AxiomZero has performed. Any future per-unit claim (e.g. "this
restored spectrum analyzer avoided X kg CO₂e") must be calculated using a
named methodology (e.g. applying CarbonSim's published model with stated
assumptions) and labeled as an estimate, not presented as a measured
result.
