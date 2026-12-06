# Lighting Control — Grounded, Real-Standard Applications

**Status:** TRL 1 planning. No physical lighting rig built yet.

## Real, standard lighting-control protocols (the actual substrate)

| Standard | What it actually defines | Maturity |
|---|---|---|
| **DMX512** (ANSI E1.11) | The entertainment-lighting industry's standard serial protocol for controlling dimmers, moving lights, and other stage/architectural lighting fixtures — up to 512 channels per universe | Decades-mature, universal in professional lighting |
| **Art-Net** / **sACN (ANSI E1.31)** | Protocols for carrying DMX512-equivalent data over standard Ethernet/IP networks, allowing many DMX universes to be distributed over a single network link | Mature, widely supported by modern lighting consoles and controllers |
| **Addressable LED protocols** (e.g. WS2812B/SK6812 single-wire, APA102 two-wire SPI-like) | Per-pixel addressable RGB(W) LED control, common in both consumer and professional "pixel mapping" lighting installations | Mature, extremely widely used in maker/production/stage contexts |

These are the only lighting-control substrates this folder proposes
building on. No new physical lighting-control bus is proposed or needed.

## The real, buildable application: sensor-telemetry-driven generative lighting control

The genuinely useful and buildable system this folder proposes is a
**real-time generative lighting controller** that:

1. Ingests a live data stream (sensor telemetry from any of this program's
   own `02-DEVICE-TRACKS/` benches, or any other defined real-time data
   source — explicitly not a fabricated or decorative data source), using
   the same "define the real field set, log it honestly" discipline as
   `06-AUTOMOTIVE-APPLICATIONS/02-fleet-diagnostics-and-sensor-retrofit.md`.
2. Runs a defined, documented (not mysterious or "emergent") mapping
   function from that data stream to a lighting-output pattern — e.g.
   sensor value → hue, rate-of-change → animation speed, threshold
   crossing → a discrete color/pattern change — in the same generative,
   signal-driven visual tradition described in
   `01-noisefold-external-review.md`, but implemented as **physical
   addressable-LED or DMX fixture control**, not video/projection content.
3. Outputs over DMX512/Art-Net/sACN to standard lighting fixtures, or over
   a WS2812B/SK6812/APA102-class protocol to an addressable LED matrix or
   strip array.

## Two concrete, named use cases

- **Use case A — AOS documentary production lighting.** The repository
  already contains a feature-length documentary production packet
  (`arrow-of-the-snoqualmie/05-PRODUCTION/`). A DMX/Art-Net-controlled
  lighting rig for interview and B-roll setups is a real, standard,
  professional production need (not novel in itself — professional
  lighting control is a mature field), and this folder's generative-mapping
  layer can additionally drive mood/ambient lighting cues from a defined
  cue-sheet data stream (e.g. timecode-driven cue triggers) during setup
  and rehearsal, reusing standard broadcast/production lighting practice.
- **Use case B — bench telemetry visualization.** A small addressable-LED
  array driven by live sensor telemetry from any `02-DEVICE-TRACKS/` bench
  (e.g. a calorimetry run's temperature channel, or the materials-screening
  bench's four-point-probe resistivity reading) as a real-time, at-a-glance
  status indicator during bench work — explicitly a monitoring/status aid,
  not a claim that the lighting pattern itself measures, proves, or
  embodies anything about the underlying physics being measured.

## What this section is explicitly not claiming

Not a claim that this generative-lighting system is a volumetric or
holographic display, or that it addresses any of the three physical
bottlenecks catalogued in
`02-why-holographic-and-volumetric-displays-have-failed.md`. It is 2D/
fixture-based physical lighting control, driven by a real-time data
mapping — a different and much more tractable engineering problem, chosen
deliberately because it is honestly buildable now.

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| LITE-R1 | Every data stream driving the generative mapping is a real, defined, logged source (sensor telemetry or a documented cue sheet) — never a placeholder/random source presented as meaningful | Prevents exactly the kind of unearned "this looks profound" presentation this program's discipline exists to avoid | Inspection |
| LITE-R2 | The mapping function from data stream to lighting output is documented explicitly (not left as an unexplained "black box" visual effect) | Keeps the system auditable and honest about what it is doing | Inspection |
| LITE-R3 | DMX/Art-Net/sACN output conforms to the published standard (ANSI E1.11/E1.31) rather than a custom/incompatible variant | Ensures interoperability with standard professional lighting fixtures, especially for Use Case A | Test |

**Interfaces**

- Data: sensor telemetry or cue-sheet source → mapping-function software
  → DMX512 (via a standard USB-DMX or Art-Net/sACN-to-DMX interface) or
  addressable-LED protocol (via a standard microcontroller LED driver,
  e.g. an off-the-shelf WS2812B-capable controller board).
- Physical: controller output → standard DMX fixture or addressable LED
  strip/matrix (both are real, commodity, off-the-shelf hardware
  categories — no custom optical or display hardware is proposed).

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| LITE-RISK1 | Overselling the system's novelty by implying it is a "hard light"/holographic breakthrough rather than standard lighting control with a generative data-mapping layer | M | M (credibility risk) | README.md's up-front honest conclusion; LITE-R2 |
| LITE-RISK2 | Electrical: addressable-LED strips/matrices draw significant current at scale and require properly rated power supplies and fusing | M | M (fire/equipment-damage risk at larger scale) | Standard LED-installation electrical practice; size power supplies to the actual LED count and current draw, not an estimate |
