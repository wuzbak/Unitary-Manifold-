# Schematic and Block Diagram — Generative Lighting Control

**Status:** TRL 1 planning diagram; no physical build.

## Phase 0 — software prototype (addressable LED matrix)

```
 [Telemetry source]                 [Documented mapping function]
  - real device-track sensor   -->    - e.g. temp -> hue
    log, OR                          - rate-of-change -> animation speed
  - clearly-labeled synthetic        - threshold crossing -> pattern change
    test data (dev only)                        |
                                                 v
                                   [Microcontroller LED driver]
                                     (off-the-shelf, WS2812B/SK6812-class)
                                                 |
                                                 v
                                   [Addressable LED matrix, e.g. 8x8/16x16]
```

## Phase 1 — production rig (DMX/Art-Net)

```
 [Production cue sheet / timecode]   [Telemetry source, optional]
              |                                |
              v                                v
         [Generative mapping-function software, from Phase 0]
                            |
                            v
              [Art-Net/sACN -> DMX512 interface]
                            |
                            v
              [Standard DMX lighting fixtures]
              (ANSI E1.11-compliant, off-the-shelf)
```

## What this diagram does not show

No optical/holographic/volumetric hardware of any kind — deliberately, per
`04-grounded-near-term-path-and-roadmap.md`'s scoping. Phase 2 (research
literacy into structured-light/swept-volume techniques) has no hardware
diagram because no build is proposed for that phase.
