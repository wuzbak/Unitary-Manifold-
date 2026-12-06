# Schematic and Block Diagrams (TRL-Labeled)

All diagrams below are text/ASCII block diagrams, not fabricated circuit
renderings. Each block is labeled with the TRL status of the file it
corresponds to, so a reader never mistakes a design sketch for a built
artifact.

## 1. Gibberlink Dedicated Acoustic Node (TRL 2–3, see `01-gibberlink-
dedicated-acoustic-node.md`)

```
                 +-------------------------------------------+
                 |             ESP32 / ESP32-S3               |
                 |  (runs vendored ggwave encode/decode core)  |
                 +-------------------------------------------+
                     ^ I2S in            | I2S out        ^ power
                     |                   v                |
       +-------------------+   +-------------------+   +----------------+
       | I2S MEMS mic      |   | I2S DAC/amp        |   | Battery +      |
       | (SPH0645 / INMP441)|   | (MAX98357A-class)  |   | charge module  |
       +-------------------+   +-------------------+   +----------------+
                                       |
                                       v
                                +---------------+
                                | Speaker/piezo |
                                +---------------+

       Optional: SSD1306 OLED on I2C for local status (matches the
       upstream ggwave ESP32 example).

       Protocol compatibility: wire format, HMAC auth, GREEN/RED/BLUE
       mode registry all reused unchanged from
       12-AZ-IP/14-sdam/gibberlink/scripts/ — this node is a new
       hardware target for an existing protocol, not a new protocol.
```

## 2. Ultrasonic Phased-Array Levitation Bench (TRL 1–2, see
`02-ultrasonic-phased-array-and-acoustic-levitation-bench.md`)

```
   +----------------+       +------------------------+
   | Arduino Nano   | ----> | L298N dual H-bridge     |
   | (phase/square-  |       | driver                  |
   |  wave generator)|       +------------------------+
   +----------------+                |         |
                                      v         v
                          +-----------------+ +-----------------+
                          | Upper dome:     | | Lower dome:     |
                          | 36x 40kHz       | | 36x 40kHz       |
                          | transducers     | | transducers     |
                          +-----------------+ +-----------------+
                                      \\         /
                                       \\       /
                                     [ focal trap /
                                       levitated object ]

   Geometry and drive parameters reproduced from Marzo, Barnes &
   Drinkwater, Rev. Sci. Instrum. 88, 085105 (2017) ("TinyLev").
```

## 3. MEMS Microphone Array / Beamforming Bench (TRL 0–1, see
`03-mems-microphone-array-and-beamforming.md`)

```
   +------------+   +------------+   +------------+   +------------+
   | I2S mic 1  |   | I2S mic 2  |   | I2S mic 3  |   | I2S mic N  |
   +------------+   +------------+   +------------+   +------------+
         \\               |                |               /
          \\              |                |              /
           +----------------------------------------------+
           |  MCU/SBC: synchronous multi-channel capture    |
           |  (feasibility of synchronous I2S on target MCU |
           |   is [UNVERIFIED] pending Phase 0 confirmation)|
           +----------------------------------------------+
                                  |
                                  v
                  +-------------------------------+
                  | Delay-and-sum beamforming DSP   |
                  | (standard technique, textbook    |
                  |  reference, not novel to this    |
                  |  program)                        |
                  +-------------------------------+
                                  |
                 +----------------+----------------+
                 v                                 v
     +----------------------+          +--------------------------+
     | Direction-of-arrival  |          | Beamformed audio ->      |
     | estimate (Phase 1)    |          | ggwave decode input       |
     |                       |          | (Gibberlink robustness    |
     |                       |          |  A/B test, Phase 2)       |
     +----------------------+          +--------------------------+
```

## Cross-reference note

These three benches are independent (no shared hardware requirement
between them), except where file 01 and file 03 both specify the same
I2S MEMS microphone part family — an intentional BOM-consolidation
choice, not a functional dependency.
