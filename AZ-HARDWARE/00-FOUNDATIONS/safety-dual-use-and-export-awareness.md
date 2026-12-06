# Safety, Dual-Use, and Export Awareness

This document is mandatory reading before any device track in
`02-DEVICE-TRACKS/` or `03-COMPUTATIONAL-CHIPS/` moves past paper design
(TRL 2) toward anything physically built (TRL 3+). It does not replace
`8-SAFETY/` — it is the hardware-specific extension of that folder's
existing policy, and every item below defers to `8-SAFETY/SAFETY/README.md`
and `DUAL_USE_NOTICE.md` at the repository root where they overlap.

**This is not legal advice.** AxiomZero is not a law firm, and nothing here
is a substitute for consulting a qualified safety officer, electrical
inspector, or export-control attorney before any real build, fabrication
run, or cross-border shipment of hardware or technical data described in
this folder.

## Physical hazard classes present in this program's device tracks

| Hazard class | Where it appears | Baseline control |
|---|---|---|
| High voltage (tens to hundreds of volts, exposed terminals) | Vacuum-tube/oscillator circuits (`03-COMPUTATIONAL-CHIPS/`), tantalum anodization baths | Treat any circuit above ~50V DC as a shock hazard requiring isolation, current-limiting, and a qualified-only handling rule. Anodization baths carry both electrical and chemical-splash risk simultaneously. |
| Vacuum/pressure vessels | Rough-vacuum chambers ("demountable" bell-jar style setups) | Any evacuated glass or acrylic vessel is an implosion hazard. Use only vessels rated for vacuum service (not improvised food-storage glass), behind a blast shield or safety enclosure, with eye protection mandatory. |
| High-temperature firing (kiln, furnace) | Ceramic substrate fabrication | Standard kiln/pottery safety applies: ventilation (ceramic firing can release fumes depending on glaze/clay body), heat-resistant surfaces, and never an unvented microwave-oven-based kiln in an occupied room without manufacturer-rated ventilation. |
| Fine metal/ceramic dust (tantalum, niobium, ceramic grog) | Cutting, grinding, or crushing tantalum foil or fired ceramic | Tantalum dust is a known inhalation and combustible-dust hazard in bulk/powder form; treat machining or grinding operations with dust collection and appropriate respiratory protection, not as a "kitchen countertop" operation. |
| Hydrogen isotope electrolysis (Pd/D, Pd/H) | Any physical build of `02-DEVICE-TRACKS/03-calorimetry-cold-fusion-falsifier-rig/` | Governed first by `8-SAFETY/SAFETY/RADIOLOGICAL_SAFETY.md` and `8-SAFETY/SAFETY/admissibility_checker.py`. Electrolytic hydrogen/deuterium generation is also an ordinary flammable-gas hazard (H₂/D₂ accumulation) independent of any LENR question, and must be vented accordingly. |
| Ionizing radiation (low probability, non-zero for LENR-adjacent work) | Calorimetry falsifier rig | `8-SAFETY/SAFETY/RADIOLOGICAL_SAFETY.md` already analyzes this; any physical rig must run proposed parameters through the existing admissibility checker before powering a real cell, full stop. |

## Dual-use and export-control awareness (not a legal determination)

Several technology classes this program plans around are commonly subject
to export-control classification in the United States (and other
jurisdictions) even at the research/hobbyist scale, depending on
specification thresholds:

- **Quantum computing hardware and certain cryogenic/control electronics**
  have drawn increasing export-control attention in several jurisdictions
  in recent years. This program's current quantum-adjacent work
  (`02-DEVICE-TRACKS/01-braided-qubit-coupling-testbed/`) stays at the
  "submit a circuit to a public commercial cloud queue" level (same as
  Product 31's own stated Phase 1), which is ordinary customer use of a
  public service, not export of controlled hardware or technical data — but
  this changes if the program ever designs or fabricates actual qubit
  hardware itself.
- **Certain high-performance materials and precision fabrication
  techniques** can carry export-control relevance depending on
  specification (this is highly fact-specific and not assessed here).
- **Radiological and nuclear-adjacent research** (the cold-fusion/LENR
  falsifier track) has its own regulatory landscape independent of export
  control, already addressed by `8-SAFETY/`.

**Standing rule:** before any device track in this folder moves from
paper/simulation (TRL ≤3) to an actual physical build involving the above
categories, flag it explicitly in that device track's own document and get
a real, qualified compliance review — this document only raises the
awareness, it does not clear anything.

## What this document does not cover

- Building-code/electrical-code compliance for any physical installation
  (defer to a licensed electrician for anything permanently wired).
- Chemical-specific Safety Data Sheets (SDS) for any reagent used in
  anodization, etching, or cleaning — obtain and read the actual SDS for
  the actual product used, every time, before use.
- Any jurisdiction-specific hobbyist/amateur radio, laser, or high-voltage
  licensing requirements that may apply to a specific build.

## Standing instruction

No device track in this folder may claim a physical build has been
completed, tested, or is "ready" for assembly until this document's
relevant hazard-class controls are explicitly addressed in that device
track's own text. Silence on safety is treated as a defect, not as
approval.
