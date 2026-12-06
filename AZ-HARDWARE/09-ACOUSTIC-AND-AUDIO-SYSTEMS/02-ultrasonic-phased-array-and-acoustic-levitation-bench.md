# Ultrasonic Phased-Array and Acoustic Levitation Bench

**Status:** TRL 1–2, grounded in a real, peer-reviewed, openly published
design. No bench has been built yet in this program.

## Why this bench is in the acoustic/audio folder, not only in hardlight

`07-HARDLIGHT-AND-LIGHTING-CONTROL/01-external-prior-art-review-acoustic-
and-metasurface-displays.md` reviews the **multimodal acoustic trap
display (MATD)** (Hirayama *et al.*, *Nature* 2019) as prior art for a
"hard light" display claim — a single particle trapped and scanned through
a volume using phased ultrasonic transducer arrays. The **transducer-array
and phased-drive electronics underlying that display are themselves a
real, separate, and more tractable acoustics/audio engineering bench** —
genuinely buildable at low cost, independent of whether this program ever
pursues a display application. This file is that bench, on its own terms.

## Real, peer-reviewed, low-cost reference design: TinyLev

**Source:** Marzo, A., Barnes, A., Drinkwater, B. W. "TinyLev: A
multi-emitter single-axis acoustic levitator." *Review of Scientific
Instruments* **88**, 085105 (2017).

- TinyLev uses **72 simple, commercially available 40 kHz ultrasonic
  transducers** (e.g. the Murata MA40S4S/MA40S4R family — confirmed via
  Murata's own published datasheet: 40.0 kHz operating frequency, 120 ± 3
  dB sound pressure level at 10 Vrms/30 cm) arranged in two opposing
  dome arrays, rather than one or two expensive Langevin-horn emitters.
- Documented performance (from the paper itself): traps objects **above
  2.2 g/cm³ density and up to 4 mm diameter**, operates at **ca. 20 V**
  (low-voltage, not the much higher voltages Langevin-horn levitators
  typically require), and consumes **10 W of input power**.
- Documented drive electronics: an **Arduino Nano** generating the square-
  wave drive signals and an **L298N dual H-bridge motor-driver module**
  to amplify them — both genuinely low-cost, widely available parts, not
  custom silicon. Two channels are driven with up to 70 V peak-to-peak and
  π/12 phase resolution; holding one channel at constant phase while
  shifting the other's phase moves the trapped object up or down.
- The paper's own stated motivation for this design is directly relevant
  here: using many small, cheap transducers instead of one or two
  expensive horns is explicitly compared, in the paper's own words, to
  "the translation from a single powerful lamp to an array of
  light-emitting diodes" — i.e. the same array-of-many-cheap-elements
  logic this program already applies to addressable LED lighting in
  `07-HARDLIGHT-AND-LIGHTING-CONTROL/03-lighting-control-grounded-
  applications.md`.

## Proposed bench (TRL 1–2: parts list grounded in the published design)

| Component | Role | Notes |
|---|---|---|
| 72× 40 kHz ultrasonic transducers (Murata MA40S4S-class or equivalent) | Phased-array emitters, two opposing 36-element domes | Commodity part, widely sold for ultrasonic distance-sensing (same family as HC-SR04-class rangefinders) |
| Arduino Nano (or any equivalent microcontroller capable of precise square-wave/phase generation) | Drive-signal generation | As published in the source paper |
| L298N-class dual H-bridge driver (or equivalent) | Signal amplification to transducer drive voltage | As published in the source paper |
| 3D-printed dome jig (two opposing hemispherical mounts) | Mechanical alignment of the transducer array to form a focal trap | Design geometry follows the paper's own published figures; this program would reproduce, not redesign, the geometry for Phase 0 |

## What this bench is for in this program, honestly

Two bounded, buildable uses — **not** a holographic-display claim (see
`07-HARDLIGHT-AND-LIGHTING-CONTROL/02-why-holographic-and-volumetric-
displays-have-failed.md` for why that is a much harder, unsolved problem
this bench does not attempt):

1. **Acoustics/phased-array engineering literacy bench.** A working,
   reproducible, peer-reviewed phased-array system is a genuinely useful
   hands-on platform for understanding beamforming, phase control, and
   standing-wave acoustics — directly useful background for
   `03-mems-microphone-array-and-beamforming.md`'s beamforming work
   (transmit-side and receive-side beamforming are the same underlying
   phase-control mathematics).
2. **Non-contact small-object manipulation demonstration** — e.g. moving a
   small foam/fused-silica test object without touching it, a real and
   useful capability for careful, no-contact positioning in a bench
   setting (distinct from, and much simpler than, claiming a full 3D
   display).

## Bounded, explicitly non-physical note on this bench and Unitary Manifold physics

This program's own `BRAIDED_SOUND_SPEED = 12/37` constant is a
cosmological scalar-field-perturbation quantity (see `src/core/*`), and
this bench's 40 kHz standing acoustic wave in air is classical acoustics.
**The only honest connection between them is that both are examples of
analyzing a physical system through standing-wave/resonance structure** —
stated once here and not expanded further, for exactly the same reason and
in exactly the same bounded form as the equivalent note in
`07-HARDLIGHT-AND-LIGHTING-CONTROL/01-external-prior-art-review-acoustic-
and-metasurface-displays.md`. No part of this bench's actual trapping
physics (radiation-pressure forces from acoustic standing waves, described
by classical fluid/acoustic wave equations) is derived from, predicted by,
or requires any Unitary Manifold result.

## TRL-staged roadmap

| Phase | TRL target | Scope | Gate to next phase |
|---|---|---|---|
| **Phase 0** | TRL 1 | Literature/BOM confirmation pass: source real transducers, confirm current pricing/availability, and reproduce the published circuit on paper before ordering parts | A complete, priced bill of materials exists and is checked against the paper's own schematic |
| **Phase 1** | TRL 2 | Build and reproduce the published TinyLev result (levitate a small EPS/fused-silica test object) | A test object is successfully trapped and held, photographed/logged as the bench's own result, not merely asserted |
| **Phase 2** | TRL 2 | Literacy extension: characterize transmit-side beamforming behavior (phase sweep, focal-point movement) as a hands-on bridge into `03-mems-microphone-array-and-beamforming.md`'s receive-side work | Documented phase-sweep behavior matches the expected beam-steering direction predicted by basic phased-array theory |

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| LEV-R1 | Bench reproduces the published TinyLev geometry and drive parameters before any modification is attempted | Establishes a known-good baseline against a peer-reviewed result before any program-specific variation | Inspection against the source paper |
| LEV-R2 | Drive voltage and power stay within the paper's documented safe operating range (ca. 20 V input, 70 Vpp across transducers, 10 W) unless a specific, justified, and logged deviation is made | Prevents overdriving commodity transducers beyond their rated 24 Vpp continuous-signal rating per the Murata datasheet | Inspection + bench measurement |

**Interfaces**

- Control: Arduino Nano firmware → H-bridge driver → transducer array
  (two phase-controlled channels).
- No data/network interface in this bench's base scope; any future
  sensor-telemetry link would reuse the same requirements/interfaces
  discipline as `06-AUTOMOTIVE-APPLICATIONS/02-fleet-diagnostics-and-
  sensor-retrofit.md`.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| LEV-RISK1 | 40 kHz ultrasonic output is inaudible but not inherently harmless at close range/high duty cycle; prolonged close-proximity exposure to high-SPL ultrasound has documented, if generally mild, human-exposure guidance limits | L | L–M (hearing/comfort, not acute injury, at the paper's documented 10 W/120 dB-class levels) | Operate the bench with standard hands-off bench practice; do not place ears or sensitive electronics directly at the array's focal axis during operation |
| LEV-RISK2 | Overselling this bench's result as "our own novel levitation technology" rather than a faithful reproduction of a published, external, peer-reviewed design | M | M (credibility risk, same pattern already flagged across this folder's sibling tracks) | This file's explicit "what this bench is for" section; any future summary must cite Marzo et al. 2017 by name, not omit it |
