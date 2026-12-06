# AZ-HARDWARE — AxiomZero Physical Hardware Program

```
AxiomZero Technologies & Consulting, SPC
Washington UBI: 606 239 876
Federal EIN: [TBD]
ThomasCory Walker-Pearson, Principal
cpo@axiomzerospc.org
```

This folder is AxiomZero's working program for **physical hardware that does
not yet exist**: schematics, roadmaps, bills of materials, existing
commercial/lab technology surveyed for modification, and honest bridge paths
from today's electronics toward hardware shaped by this monorepo's
(5, 7, 74) braided-winding geometry, irreversibility framework, and
systems-level thinking (torus/compactification analogies, PsiCat's
evidence-first discipline, the Pentad's epistemic hygiene).

**Nothing in this folder is built or tested hardware.** Every document here
is a planning, design, or survey artifact. Read
[`00-FOUNDATIONS/epistemic-status-and-trl-ladder.md`](00-FOUNDATIONS/epistemic-status-and-trl-ladder.md)
first — it is the single governing rule for how confident any claim in this
folder is allowed to sound.

## Why this folder exists

The main Unitary Manifold repository is a theory-and-software monorepo: 992
pillar slots, a Lean4/Z3/SymPy-checked formal core, and a large family of
adjacent software products (`12-AZ-IP/`) that simulate, screen, or plan
toward physical hardware (quantum circuits, materials, polariton optics,
calorimetry). None of that software has yet been run against real silicon,
real photonics, or a real lab bench. `AZ-HARDWARE/` is where that gap gets
closed honestly — one buildable, falsifiable step at a time — rather than
narrated as if it were already closed.

This mirrors the discipline already used elsewhere in the repo (see
`4-IMPLICATIONS/brain/TORUS_ARCHITECTURE.md`'s "Evidence boundary" callout
and `STATUS.md`'s running discipline of "no hardgate, score, or closure
change" on every adjacent-track entry). Hardware claims get the same
treatment: real engineering and real cited physics stay separate from
speculative correspondence, and every speculative correspondence is labeled
as exactly that.

## Folder map

| Folder | Contents |
|---|---|
| [`00-FOUNDATIONS/`](00-FOUNDATIONS/) | The TRL ladder this whole folder is held to, where every hardware idea here anchors back into the actual repo (file-by-file), the shared constants table, the systems-engineering standard (requirements/interfaces/V&V/risk, applied once a track reaches TRL 2), and the safety/dual-use/export-awareness baseline. **Read this first.** |
| [`01-ROADMAP/`](01-ROADMAP/) | The master phased roadmap, a survey of existing commercial/lab technology this program would modify rather than invent from scratch, and an honest "bridges to next-gen hardware" narrative. |
| [`02-DEVICE-TRACKS/`](02-DEVICE-TRACKS/) | One well-organized, specific folder per individual hardware effort currently in planning (braided-qubit coupling testbed, polariton/photonic vortex testbed, a calorimetry rig for the existing cold-fusion COP falsifier, a CMB-birefringence benchtop/partnership path, and a braided-lattice materials-screening bench). Each track includes a Systems Engineering Summary (requirements, interfaces, risk register). |
| [`03-COMPUTATIONAL-CHIPS/`](03-COMPUTATIONAL-CHIPS/) | A dedicated, harder-scrutiny track for computation-substrate concepts (the "what if we built a computing device whose architecture is shaped by this geometry" question). This track exists specifically to separate real, buildable engineering from numerology and overreach — see that folder's `README.md` for the method. |
| [`04-EXISTING-TECH-SURVEY/`](04-EXISTING-TECH-SURVEY/) | Plain surveys of the current state of the art (FPGAs, photonics, superconducting/trapped-ion qubits, neuromorphic/unconventional computing, precision sensors and calorimetry) that every device track and the chip track must cite against before claiming anything novel. |
| [`05-LEGACY-HARDWARE-RESTORATION/`](05-LEGACY-HARDWARE-RESTORATION/) | A dedicated program for restoring and adapting old hardware — analog test gear, 1980s–90s computing and lab equipment, and otherwise-forgotten instruments — into AxiomZero's real device tracks and daily operations, grounded in real e-waste/embodied-carbon/right-to-repair evidence, with exhaustive era-by-era use cases. |
| [`06-AUTOMOTIVE-APPLICATIONS/`](06-AUTOMOTIVE-APPLICATIONS/) | A grounded automotive/motorcycle applications track anchored to a real, named vehicle (a 2006 Chevrolet Suburban K2500, 6.0L Vortec), with verified specifications, documented failure modes, a real OBD-II/CAN telemetry retrofit plan, and an honest motorcycle/light-vehicle extension. |
| [`07-HARDLIGHT-AND-LIGHTING-CONTROL/`](07-HARDLIGHT-AND-LIGHTING-CONTROL/) | An external, cited review of real peer-reviewed prior art (acoustic-trap volumetric display, metasurface 3D vectorial holography) and of why true holographic/volumetric 3D display technology has struggled (space-bandwidth product, speckle, compute/data-rate cost), followed by an honestly-scoped, buildable sensor-telemetry-driven generative lighting-control roadmap — explicitly not a claim of solved holography. |
| [`08-POWER-GRID-RESILIENCE/`](08-POWER-GRID-RESILIENCE/) | A grounded survey of real, already-deployed North American "self-healing grid" technology (FLISR/ADMS/DACR, synchrophasors/NASPInet) and a bounded, non-grid-connected AxiomZero contribution/partnership path, modeled on the CMB-birefringence track's precursor-and-partnership pattern. |
| [`09-ACOUSTIC-AND-AUDIO-SYSTEMS/`](09-ACOUSTIC-AND-AUDIO-SYSTEMS/) | A dedicated acoustic/audio hardware track: a purpose-built, non-phone Gibberlink transceiver node grounded in this monorepo's own `12-AZ-IP/14-sdam`/`15-pentacorder` software and the upstream `ggwave` project's own ESP32 reference firmware; a real, peer-reviewed, low-cost ultrasonic phased-array acoustic-levitation bench (TinyLev); MEMS microphone array/beamforming literacy; and an honest, bounded accounting of what this specific monorepo's existing software and conventions add to from-scratch acoustic hardware. |

## Governing rules (do not relax these)

1. **TRL-labeled, always.** Every claim carries a Technology Readiness Level
   (see `00-FOUNDATIONS/epistemic-status-and-trl-ladder.md`). Nothing in this
   folder is allowed to read as if it were already built, tested, or
   validated unless it actually was, with a citation.
2. **Anchor before analogy.** Any time a document says "this device
   implements/instantiates the repo's X," it must point to the specific
   repo file that defines X, and it must say plainly whether the hardware
   claim is (a) a literal engineering use of that module's output (e.g.
   exporting `kk_vqe.py`'s ansatz to a real cloud qubit backend) or (b) a
   structural/naming analogy only (e.g. "coprime oscillator counts," which
   is inspired by the (5,7) braid but is not a derivation from it). Category
   (b) claims may never be upgraded to category (a) language.
3. **No fabricated numbers.** Costs, part numbers, vendor names, and
   physical constants must be real and checkable, or explicitly marked
   `[ESTIMATE]` / `[UNVERIFIED]`. Treat this the same way the AOS packet
   treats the EIN field: an honest placeholder beats an invented number
   every time.
4. **Safety and legality first.** Every device track that involves heat,
   vacuum, high voltage, radioactive or quasi-radioactive materials (Pd/D
   electrolysis falls here), or export-controlled technology classes
   (quantum computing and some photonics hardware are export-control-aware
   categories) must link `00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`
   and may not omit its own risk section.
5. **Theoretical until built and tested.** This is the standing instruction
   this folder was created under. Repeat it in every device track's
   epistemic-status line, because it is the single most important sentence
   in this folder.
6. **Proportionate systems engineering, applied not just claimed.** Any
   track at TRL 2 or above states its requirements, interfaces,
   verification method per requirement, and risk register per
   `00-FOUNDATIONS/systems-engineering-standards.md` — not only prose
   describing intent.

## Relationship to the rest of the repository

- `AZ-HARDWARE/` does **not** change any hardgate pillar's status, score, or
  closure. It cannot promote an adjacent-track module to hardgate status by
  proposing hardware for it.
- `AZ-HARDWARE/` is downstream of and subordinate to `STATUS.md`,
  `FALLIBILITY.md`, and `proof/TIER_1_FORMAL.md`. If a device track implies a
  physics claim that those documents do not make, the device track is wrong,
  not the other way around.
- Where a product already exists in `12-AZ-IP/` (e.g. Product 31's braided
  qubit ansatz export, Product 29's polariton vortex analyzer, Product 30's
  materials screening engine, Product 28's calorimetry console), this
  folder's job is to plan the *physical* next step for that software, not to
  duplicate it.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*
*Hardware planning synthesis, document engineering, and grounding discipline
in this folder: **GitHub Copilot** (AI), reviewed against the standing
PsiCat/Pentad evidence rules used throughout AxiomZero's work.*
