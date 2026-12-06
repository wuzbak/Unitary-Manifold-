# MEMS Microphone Array and Beamforming

**Status:** TRL 0–1, literacy/engineering-practice layer. No array built
yet in this program.

## Why this is its own file

Both sibling files in this folder need directional/robust acoustic
sensing eventually: the Gibberlink node
(`01-gibberlink-dedicated-acoustic-node.md`) benefits from better decode
robustness against ambient noise and multiple simultaneous senders, and
the levitation bench's natural TRL-2 extension
(`02-ultrasonic-phased-array-and-acoustic-levitation-bench.md`, Phase 2)
is transmit-side beamforming, whose receive-side mathematical dual is
microphone-array beamforming. This file is the shared literacy base, kept
separate so neither sibling file has to re-derive it.

## What beamforming actually is, stated plainly (no overclaim needed here)

A microphone array estimates a sound's direction of arrival, or isolates
sound from one direction while suppressing others, by exploiting the tiny
time-of-arrival differences between microphones at known, fixed spacing.
This is **standard, widely deployed DSP** — it ships in every smart
speaker and modern laptop array today — and needs no novelty claim
whatsoever in this file; the honest framing here is "apply a mature,
well-understood technique to this program's own two upstream use cases,"
not "invent a new beamforming method."

## Real, grounded hardware building blocks

| Component | Role | Notes |
|---|---|---|
| Multiple I2S MEMS microphones (e.g. INMP441, same part family already named in `01-gibberlink-dedicated-acoustic-node.md`) at known fixed spacing | Array sensing elements | Reusing the same microphone part across both files keeps the BOM and firmware code path shared, not duplicated |
| Microcontroller or SBC with enough I2S/multi-channel ADC capacity to sample all array elements synchronously (e.g. ESP32-S3, which supports multiple I2S peripherals) | Synchronous multi-channel capture | Synchronization/sample-alignment across channels is the single hardest practical requirement for a correct beamformer — flagged explicitly, not glossed over |
| Beamforming algorithm (delay-and-sum is the simplest correct starting point; this file does not propose a novel algorithm) | Direction-of-arrival estimation / directional gain | Delay-and-sum is textbook DSP; a from-scratch implementation in this program should cite a standard reference (e.g. Van Trees, *Optimum Array Processing*) rather than being presented as original |

## Grounded application to this program's own two upstream tracks

1. **Gibberlink decode robustness.** A 2–4 element MEMS array on the
   dedicated node (file 01) lets the node apply basic beamforming/noise
   suppression before handing audio to the `ggwave` decoder, which should
   measurably improve decode success rate in noisy environments versus the
   single-microphone baseline — but this improvement is **not yet
   measured** in this program and must not be asserted as a number until a
   real A/B test (single-mic vs. array, same noise environment, same
   `ggwave` payload) is run and logged.
2. **Levitation-bench receive-side instrumentation.** Characterizing the
   levitation bench's actual radiated acoustic field (as opposed to only
   trusting the published design) is a natural, bounded use for a small
   microphone array as a measurement instrument, not a production feature.

## Honest novelty scoping

Nothing in this file claims a new beamforming algorithm, a new microphone,
or a new DSP technique. The only scoped, bounded claim this file supports
is: applying mature, standard beamforming to this program's own specific
Gibberlink-decode-robustness and levitation-bench-instrumentation use
cases is a reasonable, buildable next step that has not yet been attempted
in this monorepo specifically.

## TRL-staged roadmap

| Phase | TRL target | Scope | Gate to next phase |
|---|---|---|---|
| **Phase 0** | TRL 0 | Literature/reference study: delay-and-sum beamforming fundamentals, confirm ESP32-S3 multi-I2S synchronous sampling is actually achievable with off-the-shelf firmware support (not yet independently verified in this research pass — flagged as `[UNVERIFIED]`) | A written, cited technical note exists confirming or disconfirming synchronous multi-channel I2S capture feasibility on the target MCU |
| **Phase 1** | TRL 1 | Build a minimal 2-microphone array, confirm basic direction-of-arrival discrimination against a known test-tone source | Measured DoA estimate matches the known physical source direction within a stated, logged tolerance |
| **Phase 2** | TRL 1 | Apply the array to the Gibberlink decode-robustness A/B test named above | A logged, reproducible before/after decode-success-rate comparison exists (numbers reported only once actually measured) |

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| MIC-R1 | All array microphones sample synchronously within a stated, bounded timing tolerance | Beamforming correctness depends entirely on known relative timing; unsynchronized sampling silently produces wrong directional results | Bench measurement with a shared test clock/tone |
| MIC-R2 | Any reported decode-robustness improvement must cite the specific before/after test conditions (noise type, SPL, distance) alongside the number | Prevents an unqualified, easily-overclaimed performance number from entering program documentation | Documentation review against this requirement before any claim is published |

**Interfaces**

- Audio in: multiple I2S MEMS microphones → synchronized multi-channel
  capture → beamforming DSP → (for the Gibberlink use case) `ggwave`
  decode input.
- No actuator/output interface in this file's base scope.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| MIC-RISK1 | Multi-channel I2S synchronization on the target MCU is harder or less supported than assumed, stalling Phase 0 | M | L (delays this literacy track, does not block files 01/02's own independent progress) | Phase 0 is explicitly scoped as a feasibility check before any hardware purchase |
| MIC-RISK2 | A future contributor reports a decode-improvement number without the required test-condition documentation (MIC-R2) | M | M (credibility) | MIC-R2 verification step above |
