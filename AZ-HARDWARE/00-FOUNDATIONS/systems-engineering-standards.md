# Systems Engineering Standards for AZ-HARDWARE

**Status:** Process document. Governs how every device track and chip track
in this folder documents requirements, interfaces, verification, and risk —
independent of and in addition to the TRL ladder in
`epistemic-status-and-trl-ladder.md`. The TRL ladder says *how confident a
claim is allowed to sound*; this document says *how an engineering effort
is organized* once a claim reaches TRL 2 or above. Below TRL 2 (idea/
numerology stage), full systems-engineering artifacts are not required —
only the TRL label and claim-class statement are.

This follows standard, widely used systems-engineering practice (the kind
codified in INCOSE's Systems Engineering Handbook and NASA's Systems
Engineering Handbook, NASA/SP-2016-6105), adapted to the scale AxiomZero
actually operates at (a small team planning benchtop and cloud-hardware
efforts, not a multi-contractor aerospace program). It is not a claim that
AxiomZero is pursuing formal INCOSE/NASA certification or process
compliance — only that the same proven discipline (requirements
traceability, defined interfaces, a verification plan per requirement, and
an explicit risk register) is applied at an appropriate scale.

## 1. Requirements statement (every track at TRL 2+)

Each device track's README must state, in a short table, its **top-level
requirements** in the form:

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|

- Requirement IDs are stable (`TRK-01-R1`, `TRK-01-R2`, ...) so later
  documents, risk entries, and test reports can reference them without
  re-stating them.
- A requirement with no stated verification method is not yet a
  requirement — it is still an intention, and should be written as TRL 0–1
  prose instead of placed in the requirements table.
- Requirements must be things that can actually be checked true or false
  (e.g. "measured excess heat, if any, is reported with stated calorimeter
  uncertainty" is a requirement; "demonstrate the physics works" is not).

## 2. Interface definition (every track at TRL 2+)

Each track states its **interfaces** — every point where the track's
hardware or software exchanges something (power, data, optical signal,
mechanical mounting, a software API call) with something outside itself.
At minimum: power interface, data/control interface, and (where physical)
mechanical/environmental interface. An interface with an unspecified
voltage, connector, protocol, or data format is flagged `[INTERFACE TBD]`
rather than silently assumed.

## 3. Verification and validation (V&V) approach

Every requirement in the requirements table maps to one of:
- **Inspection** — reading documentation/design and confirming a property
  (e.g. "uses a sub-50 nm vacuum channel" is inspectable against a vendor
  datasheet, not measurable by AxiomZero directly).
- **Analysis** — a calculation or simulation (e.g. the NoC topology
  simulation in `03-COMPUTATIONAL-CHIPS/`).
- **Demonstration** — running the system and observing qualitative
  behavior (e.g. "the calorimeter cell powers on and logs data").
- **Test** — a quantitative measurement against a stated pass/fail
  threshold (e.g. a calorimetry COP measurement against the falsifier's
  defined null-result band).

A claim that a requirement is "met" without stating which of these four
methods was used, and without the actual result, does not satisfy this
standard.

## 4. Risk register (every track at TRL 2+)

A short table:

| ID | Risk | Likelihood (L/M/H) | Impact (L/M/H) | Mitigation |
|---|---|---|---|---|

Risk entries must be specific engineering/safety/schedule/cost risks (e.g.
"vendor lead time for Pd foil exceeds 8 weeks," "electrolysis cell gas
buildup if ventilation fails") — not restatements of the general epistemic
caveat that the underlying theory is unproven (that caveat belongs in the
TRL/claim-class statement, not the risk register, which is about
engineering execution risk given the plan as stated).

## 5. Failure modes worth naming explicitly

For any track involving a physical hazard (per
`safety-dual-use-and-export-awareness.md`), the risk register must include
at least one entry per hazard class present (e.g. thermal runaway, gas
accumulation, high-voltage arc, laser exposure) rather than relying on the
safety document's general hazard table alone to cover track-specific
failure modes.

## 6. What this does not require

- No formal configuration-management tooling, no contractor-grade design
  review board, no ISO-9001-style quality system. This is proportionate
  rigor for a small, honest engineering effort, not a simulation of a large
  aerospace program's paperwork for its own sake.
- No retroactive rewrite of every existing document in this folder into a
  heavier format than its current TRL warrants. Tracks at TRL 0–1 keep
  their existing narrative form; the requirements/interfaces/V&V/risk
  tables are added once a track moves to TRL 2 (see each track's own
  "Systems Engineering Summary" section, added where applicable).
