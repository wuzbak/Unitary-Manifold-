# Gibberlink Dedicated Acoustic Node (Non-Phone Hardware)

**Status:** TRL 2–3 design, grounded in real upstream and in-repo code. No
physical node has been built yet in this program.

## The gap this fills

`12-AZ-IP/14-sdam/gibberlink/README.md` and
`12-AZ-IP/15-pentacorder/docs/NEXT_GEN_HARDWARE.md` describe a real,
working Gibberlink/ggwave stack — but every deployment described there
runs on **general-purpose Android phone hardware** (BV9900 Pro, Galaxy S24
Ultra/S25 Ultra, Pixel 10). A phone is expensive, power-hungry, has a
general-purpose OS attack surface, and is overkill for a node whose only
job is to send and receive ggwave-encoded acoustic packets (e.g. a fixed
Green-mode sensor listener, or a Red-mode emergency beacon that needs to
run for days on a battery). A **dedicated, purpose-built acoustic
transceiver node** is the real, buildable next step.

## Real upstream prior art this design builds on directly

The `ggwave` project itself (the same library this monorepo's
`12-AZ-IP/14-sdam/app/core/audio/src/main/cpp/ggwave/` already vendors)
ships a reference embedded example at
`github.com/ggerganov/ggwave/tree/master/examples/esp32-rx`: an **ESP32
microcontroller receiver** that decodes ggwave audio either from the
ESP32's built-in 12-bit ADC (external analog mic module) or from an **I2S
MEMS microphone** (the example documents the Adafruit SPH0645 board and
its exact pin mapping: GPIO 26 → BCLK, GPIO 33 → Data/DOUT, GPIO 25 →
LRCL), with results optionally shown on an attached OLED display. This is
not a hypothetical — it is real, published, MIT-licensed reference
firmware from the same upstream project this monorepo already depends on.

## Proposed node design (TRL 2–3: buildable today from commodity parts)

| Component | Role | Example commodity part |
|---|---|---|
| ESP32 or ESP32-S3 microcontroller | Runs the ggwave encode/decode (the same C/C++ `ggwave` core already vendored in `12-AZ-IP/14-sdam/app/core/audio/src/main/cpp/ggwave/`) | ESP32-WROOM-32 / ESP32-S3-DevKitC — the S3 variant is the same chip family `NEXT_GEN_HARDWARE.md` already names for the CSI-sniffer bridge, so one hardware family covers both Gibberlink audio and the existing Wi-Fi-spatial bridge role |
| I2S MEMS microphone | Audio input for decode | SPH0645 (used in the upstream `ggwave` ESP32 example) or INMP441 (a widely available, well-documented I2S MEMS mic with public ESP32 reference firmware) |
| Small speaker or piezo buzzer + audio amplifier (e.g. MAX98357A I2S DAC/amp module) | Audio output for encode/transmit | Any 8Ω 1–3W speaker; MAX98357A is a common, cheap I2S-in class-D amp breakout |
| Battery + charge/power-management module | Field-deployable power for Red/Green-mode operation away from mains | Standard 18650 Li-ion cell + TP4056-class charge module |
| Optional OLED display | Local status/debug (matches the upstream example) | SSD1306 128×64 I2C OLED |

## Where the node plugs into this monorepo's existing software, honestly

This is an **integration claim, not a new-protocol claim**: the node runs
the same `ggwave` core and the same GREEN/RED/BLUE mode conventions already
defined in `12-AZ-IP/14-sdam/gibberlink/scripts/modes.py`, so a message
encoded/decoded on this dedicated node is interoperable with a phone
running the existing `encode_message.py`/`decode_wav.py` scripts without
any protocol change. The node's firmware is new (porting the vendored
`ggwave` C++ core and the Python-side mode/auth conventions to ESP-IDF
firmware); the protocol and wire format are not.

## Honest novelty scoping

Dedicated ESP32-class ggwave transceiver hardware is **not a new idea**
(the upstream project's own example proves that) — what has not been found
during this research pass is a **purpose-built, battery-powered, field
node pre-wired to this monorepo's specific GREEN/RED/BLUE mode registry,
HMAC-signed acoustic-auth convention
(`12-AZ-IP/14-sdam/gibberlink/scripts/acoustic_auth.py`), and audit-log
convention (`audit_log.py`)**. That narrower, bounded claim — "this exact
combination of upstream firmware plus this program's own protocol
conventions" — is what Phase 1 below would actually test, not a claim that
the underlying ESP32-ggwave combination itself is new.

## TRL-staged roadmap

| Phase | TRL target | Scope | Gate to next phase |
|---|---|---|---|
| **Phase 0** | TRL 1–2 | Reproduce the upstream `ggwave` ESP32-rx example exactly as published, confirm it decodes a message encoded by this monorepo's existing `encode_message.py` | A phone-encoded ggwave message is successfully decoded on the ESP32 node, logged with a timestamp |
| **Phase 1** | TRL 2–3 | Port the GREEN/RED/BLUE mode registry and HMAC acoustic-auth check into ESP-IDF firmware; add the speaker/amp output path for node-to-node (not just phone-to-node) transmission | A fully node-to-node round trip (encode on node A, decode on node B) succeeds with auth verification, matching the existing `roundtrip_test.py` behavior |
| **Phase 2** | TRL 2–3 | Battery/enclosure packaging for field deployment (Green-mode passive listener or Red-mode beacon use case named in the existing Gibberlink docs) | A node runs unattended on battery power for a defined test duration (e.g. 72 hours) without firmware failure |

## Systems Engineering Summary

**Requirements**

| ID | Requirement | Rationale | Verification method |
|---|---|---|---|
| ACO-R1 | Node firmware uses the vendored `ggwave` core (or a verified-compatible rebuild of it), not a reimplementation, to guarantee wire-format compatibility with existing phone-based nodes | Prevents a silent protocol fork that breaks interoperability with the existing Android stack | Inspection + roundtrip test against an existing phone node |
| ACO-R2 | Mode (GREEN/RED/BLUE) and auth behavior on the node matches `modes.py`/`acoustic_auth.py`'s documented parameters (volume, auth-required flag, redundancy) exactly | Keeps the node a drop-in participant in the existing protocol rather than a parallel, incompatible system | Test against the Python reference implementation |
| ACO-R3 | Every node event (decode success/failure, auth result) is logged in a format compatible with `audit_log.py`'s transcript/audit convention | Preserves this program's existing audit discipline for a new hardware class | Inspection |

**Interfaces**

- Audio in: I2S MEMS microphone → ESP32 I2S peripheral → `ggwave` decode.
- Audio out: `ggwave` encode → I2S DAC/amp module → speaker.
- Power: battery + charge-management module, no mains dependency required
  for field deployment.

**Risk register**

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| ACO-RISK1 | ESP32 I2S/ADC audio quality is lower than a modern phone's dedicated audio DSP (no Aqstic-class hardware acoustic processing per `NEXT_GEN_HARDWARE.md`), reducing decode range/reliability versus the phone-based deployments | M | M (functional, not safety) | `noise_calibrate.py`'s existing calibration methodology should be ported and re-run on the node hardware specifically before claiming a usable range |
| ACO-RISK2 | Battery-powered Red-mode (emergency/GPS) use implies a safety-adjacent claim; firmware bugs causing false/stale emergency broadcasts would be a real credibility and safety risk | L | H (if ever actually relied upon in an emergency) | Phase 2 does not claim emergency-readiness; any future claim of field-emergency suitability requires its own dedicated reliability test plan, explicitly out of scope here |
