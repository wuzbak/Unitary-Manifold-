# Camera Package — Dual Blackmagic Pocket Cinema Camera 6K G2

Verified specs (Blackmagic Design official tech specs, confirmed via
current product page):

- **Sensor:** Super 35, 6144 x 3456, HDR, dual native ISO, EF lens mount.
- **Recording resolutions:** 6144x3456 (6K) up to 50 fps; 6144x2560 (6K
  2.4:1) up to 60 fps; 5744x3024 (5.7K 17:9) up to 60 fps; 4096x2160 (4K
  DCI) up to 60 fps; 3840x2160 (UHD) up to 60 fps; 3728x3104 (3.7K 6:5
  anamorphic) up to 60 fps; 2880x1512 (2.8K 17:9) up to 120 fps; 1920x1080
  (HD) up to 120 fps.
- **Codec:** Blackmagic RAW (BRAW), direct recording to CFast 2.0 or USB-C
  disks.
- **Project frame rates supported:** 23.98, 24, 25, 29.97, 30, 50, 59.94,
  60 fps.

## Two-body configuration for this production

- **Camera A — "the macroscopic record":** 6K 2.4:1 @ 24fps, BRAW 8:1 (per
  original spec target). Mounted on a fluid-head tripod or gimbal.
  Neutral cine primes: 24mm, 35mm, 50mm. Holds wide/medium compositions for
  the duration of a full unit of labor (the "observational hold rule").
- **Camera B — "the phase-transition lens":** 2.8K 17:9 @ 120fps, BRAW
  8:1 — this is within the camera's verified spec (2880x1512 up to 120fps).
  Handheld/macro rig, 100mm f/2.8 macro lens + circular polarizer.
  Isolates the micro-boundary where force meets resistance (steam, silt,
  sparks, sap, water tension).

## Media and storage math (105-minute cut, ~12:1 shooting ratio)

- Target: ~21 hours of raw BRAW across two bodies for a 105-minute final
  cut.
- Field media: plan 4 TB of NVMe/CFast capacity, with a same-day backup
  workflow (never leave a shoot day's only copy on the capture card).
- Master archive: 24 TB RAID-5, edited in DaVinci Resolve Studio (see
  `06-POST-PRODUCTION/resolve-workflow-and-assembly-plan.md`).

## Solo-mode gear note

A single operator running both bodies on the same action needs either (a)
Camera A on a tripod/gimbal left rolling while the operator runs Camera B
handheld, or (b) sequential passes when that isn't possible — see
`00-ADMINISTRATION/team-and-roles.md` for the full solo-workflow logic.
Pack light, fast-access camera bags for both bodies so a solo operator can
reconfigure between a locked-wide and handheld-macro setup in under two
minutes.
