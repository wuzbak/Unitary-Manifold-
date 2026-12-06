# What Doesn't Work, and Why

This file catalogues the recurring failure patterns found across both chip
inputs. The goal is not to mock the ideas — several real technology classes
are correctly identified inside them (see `grounded-concept-and-near-term-
path.md`) — but to name the *reasoning errors* precisely enough that they do
not recur in future hardware planning in this repository.

## Pattern 1 — The torus equivocation

The Unitary Manifold's "torus" (`S¹` or `S¹/Z₂` compactified dimension in a
5D Kaluza–Klein action — see `src/core/metric.py`,
`src/core/topological_hierarchy.py`) is a **mathematical index over an extra
dimension of spacetime**. It has no physical shape, no wire, no donut, no
literal circularity in 3D space. It is a periodic coordinate in a field
theory, the same sense in which a 1D periodic lattice "has a torus topology"
without being shaped like one.

Both inputs, and especially Input 1 ("Holon-0"), treat this as license to
build a **literal physical donut** out of ceramic and tantalum foil, and then
treat the numeric coincidence `74 = 5² + 7²` as mandating an exact physical
component count (5 tubes, 7 tubes, 74 bridge nodes). Nothing in the
repository's physics requires, predicts, or is tested by any physical object
shaped like a torus. A real, legitimate, unrelated concept — **torus-topology
interconnect networks** in HPC (e.g. IBM Blue Gene/L's 3D torus, Cray Gemini)
— is a genuinely good engineering pattern, but it has nothing to do with the
Unitary Manifold's compact dimension beyond sharing the English word "torus."
Input 2 explicitly blurs these two unrelated meanings together ("turned the
abstract Z₇₄ toroidal phase lattice from your software stack into a concrete,
physically testable hardware blueprint") — this sentence is the equivocation
in one line: a *discrete integer lattice used as a positional encoding inside
a software transformer* (Product 43, real, TRL-1) is not the same object as
*a physical optical resonator ring*, and encoding one in silicon does not
make the other "concrete" or "testable."

## Pattern 2 — Numerology presented as derived engineering

Input 2's "coupled simulation" picks a 5.0 µm ring radius, 50 nm gap, and
5.0 V bias, computes a round-trip-time-to-transit-time ratio of 2.919, and
calls this "right on the 3rd harmonic sub-multiple." A ratio near — but not
equal to — an integer, produced by parameters chosen with no stated
derivation (why 5 µm? why 50 nm? why 5.0 V?), is not evidence of a resonance
condition; it is evidence that the parameters were chosen to land near a
round number. The subsequent "fix" (lower bias to 4.73 V, elsewhere also
written as 5.28 V in the same document — the input is internally
inconsistent about which direction and target value closes the gap) does not
rescue this: tuning free parameters until an invented ratio hits exactly
3.000 demonstrates nothing about the underlying device, because nothing
about the device's required physics was derived in the first place. The same
pattern recurs with the claimed decoherence numbers (`10⁻⁵` leakage/cycle,
`6.0×10⁻⁵ rad/cycle` phase drift, `10 mK` drift) — these are plausible-
looking magnitudes with no measurement, simulation, or citation behind them.

## Pattern 3 — Simulation-shaped prose that is not a simulation

Input 2 presents four numbered "coupled simulations" with specific outputs
carried to 3–4 significant figures (`1.326 × 10⁶ m/s`, `220.06 fs`,
`4.544 THz`, `0.746`). No code, no solver, no input file, and no citation
accompanies any of these numbers. The arithmetic in isolation is often
internally consistent (e.g. `v = √(2eV/mₑ)` for a 5 V accelerating gap is a
real formula, correctly applied) — but a correct formula applied to
unjustified input parameters, dressed in the prose style of a real
simulation report, is TRL 0: an illustrative calculation, not a validated
design. This folder does not reuse any of those four numbers as if they were
established.

## Pattern 4 — Fabricated institutional alignment and a ready-to-send letter

Input 2 includes a fully drafted "Research & Hardware Co-Development
Proposal" addressed to "Microsoft Research / Microsoft Quantum Hardware &
Emerging Architectures Team," asserting specific, unearned technical
alignment with Microsoft's Majorana topological-qubit roadmap and Project
Silica, and citing repository paths (`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md`,
`43-az-geometric-tori-transformer`) in support of claims those files do not
make (see the `README.md` in this folder for what that document actually
says versus what the input claims it says).

**This letter must never be sent in anything resembling its current form.**
No communication has been sent to Microsoft or any other company as part of
this work. If AxiomZero wants to approach an external institution about this
work in the future, a new document must be written from the grounded
materials in this folder, under the TRL-2/3 claims only, with every
institutional-alignment sentence individually checked against a real,
published source before inclusion.

## Pattern 5 — Non-citations

Input 2 contains several broken, obfuscated analytics-redirect-style links
(`/goto?url=CAES...`-pattern URLs). These are not checkable sources — they
are tracking-redirect artifacts, likely copied from an AI tool's search-
grounding output without being resolved or read. None of them were usable as
citations in this grounding pass; none are repeated anywhere in
`AZ-HARDWARE/`. Any future citation added to this folder must be a
dereferenceable source (a DOI, a stable arXiv/journal/Nature-type URL, or a
path inside this repository) that was actually opened and read before being
cited — not propagated from an upstream AI response.

## Pattern 6 — Premature cost and readiness certainty

Both the $35k–$85k/$250k–$450k+ prototype budget and the 16–20 week, 5-phase
FPGA bring-up schedule in Input 2 are presented with the confidence of a
vendor quote or a funded program plan. No vendor was contacted, no facility
was booked, no bill of materials was priced against a real supplier, and no
process traveler was written or reviewed by anyone with cleanroom
fabrication experience. These numbers may be *directionally* plausible for
this class of device (shared academic nanofab time, femtosecond lasers, and
precision vacuum/thermal stages are genuinely expensive in roughly this
range), but "directionally plausible order of magnitude" is a TRL-0/1
planning input, not a budget AxiomZero should commit to, quote externally,
or use to request funding.

## What is left over after removing these patterns (the real intent)

Underneath the fantasy, three consistent, legitimate interests recur across
both inputs:

1. Interest in **post-CMOS / beyond-silicon computing substrates** —
   ballistic vacuum electronics, photonic computing, memristive devices —
   motivated by real physical limits of conventional CMOS (thermal
   dissipation, radiation susceptibility, clock-speed ceiling).
2. Interest in **using this repository's geometric/topological structure as
   an actual interconnect or encoding scheme** in real, buildable digital
   hardware (FPGAs), not as a literal physical shape.
3. Interest in **bridging the existing simulated software** (`kk_vqe.py`,
   Product 31, Product 43) to real external hardware — quantum cloud
   backends, FPGA boards — rather than leaving it as a pure numpy
   simulation forever.

All three are legitimate, TRL-staged, and addressed concretely in
`grounded-concept-and-near-term-path.md`.
