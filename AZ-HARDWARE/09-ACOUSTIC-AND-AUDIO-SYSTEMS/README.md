# 09 — Acoustic and Audio Systems: Method and Status

```
AxiomZero Technologies & Consulting, SPC
Washington UBI: 606 239 876
Federal EIN: [TBD]
ThomasCory Walker-Pearson, Principal
cpo@axiomzerospc.org
```

**Folder:** `AZ-HARDWARE/09-ACOUSTIC-AND-AUDIO-SYSTEMS/`
**Status:** TRL 0–2, mixed. This folder spans a near-term buildable node
(Gibberlink dedicated hardware, TRL 2–3, directly extending software this
monorepo already ships) through a real but harder bench (ultrasonic
phased-array levitation, TRL 1–2, off-the-shelf parts, well-published open
design) to an honest literacy practice (MEMS microphone arrays and
beamforming, TRL 0–1). Every claim here is held to
`00-FOUNDATIONS/epistemic-status-and-trl-ladder.md`, exactly like every
other folder in `AZ-HARDWARE/`.

## Why this folder exists

AxiomZero asked for a dedicated acoustic/audio hardware track that thinks
in many directions at once — not a single device, but a family: (1) real,
purpose-built hardware for this monorepo's own **Gibberlink** AI-to-AI
acoustic protocol stack (`12-AZ-IP/14-sdam/`, `12-AZ-IP/15-pentacorder/`),
which today runs only on general-purpose phone hardware; (2) a genuine,
peer-reviewed physical technology — ultrasonic phased-array acoustic
levitation/trapping — that connects honestly to this folder's own
`07-HARDLIGHT-AND-LIGHTING-CONTROL/` review of acoustic-trap volumetric
displays; and (3) MEMS microphone array/beamforming literacy, because
every acoustic-sensing or acoustic-communication hardware track in this
program eventually needs it. This folder also takes seriously the
instruction to be "a champion of the monorepo and our effort" — see
`04-what-the-manifold-framework-actually-adds.md` for the honest, bounded
version of that case: what this specific monorepo's **already-written,
already-tested software** gives a from-scratch acoustic-hardware project
that it would not otherwise have, stated as a real software/engineering
advantage, not a physics claim.

## What this folder concludes, stated up front

- **Gibberlink today runs on general-purpose phone hardware** (BV9900 Pro,
  Galaxy S24 Ultra — see `12-AZ-IP/15-pentacorder/docs/NEXT_GEN_HARDWARE.md`)
  and a real Android app with a native C++ ggwave JNI bridge
  (`12-AZ-IP/14-sdam/app/core/audio/`). A **dedicated, purpose-built
  acoustic transceiver node** — not a phone — is a real, buildable,
  TRL 2–3 next step, and the upstream `ggwave` project itself already
  ships a reference ESP32 receiver example this program can build
  directly on. See `01-gibberlink-dedicated-acoustic-node.md`.
- **Ultrasonic phased-array acoustic levitation** (the same underlying
  physics as the Nature-published MATD acoustic-trap display reviewed in
  `07-HARDLIGHT-AND-LIGHTING-CONTROL/01-external-prior-art-review-acoustic-
  and-metasurface-displays.md`) is real, peer-reviewed, and buildable today
  from off-the-shelf parts at low cost and low voltage (the published
  **TinyLev** design). See
  `02-ultrasonic-phased-array-and-acoustic-levitation-bench.md`.
- **MEMS microphone arrays and beamforming** are the literacy layer every
  acoustic track in this folder eventually needs (better Gibberlink
  decode robustness, directional acoustic sensing). See
  `03-mems-microphone-array-and-beamforming.md`.
- **The honest "what does the Manifold framework add" case** is answered
  concretely in `04-what-the-manifold-framework-actually-adds.md`: real,
  already-written software this monorepo owns (HMAC-signed acoustic auth,
  Reed-Solomon-coded FSK transport, a typed GREEN/RED/BLUE operational-mode
  registry, an audit-logging convention, and a cross-track
  telemetry-to-hardware-output convention already used in
  `06-AUTOMOTIVE-APPLICATIONS/` and `07-HARDLIGHT-AND-LIGHTING-CONTROL/`) —
  not a claim that this repository's physics governs acoustics.

## What this folder is not

- Not a claim that this repository's (5,7,74) braided-winding geometry,
  radion field, or any other Unitary Manifold physics result governs,
  predicts, or is required by any acoustic transducer, microphone,
  levitation bench, or communication protocol in this folder. Where a
  physics constant from this repository (e.g. `BRAIDED_SOUND_SPEED`) is
  mentioned anywhere in this folder, it is flagged explicitly as a
  **bounded, thematic, standing-wave-vocabulary observation**, never a
  derivation or mechanistic claim — the same discipline already applied in
  `07-HARDLIGHT-AND-LIGHTING-CONTROL/01-external-prior-art-review-acoustic-
  and-metasurface-displays.md`.
- Not a claim that AxiomZero has built or shipped any of the hardware
  described here. Every file is a planning/design document unless it
  explicitly cites a build log.
- Not a claim of novelty for the underlying physics (acoustic levitation,
  FSK data-over-sound, MEMS beamforming are all real, decades-to-years-old,
  externally published technologies, cited as such). The novelty claim, to
  the extent one is made at all, is narrowly scoped in
  `04-what-the-manifold-framework-actually-adds.md` to the *integration*
  with this monorepo's own existing software and device-track conventions
  — not to the physics.

## Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This file — method, status, and scope boundary |
| `01-gibberlink-dedicated-acoustic-node.md` | A purpose-built, non-phone Gibberlink transceiver node design, grounded in the upstream `ggwave` ESP32 example and this monorepo's own `12-AZ-IP/14-sdam/` and `12-AZ-IP/15-pentacorder/` software |
| `02-ultrasonic-phased-array-and-acoustic-levitation-bench.md` | A real, peer-reviewed, low-cost (TinyLev-derived) ultrasonic phased-array bench, with an honest link to the acoustic-trap display reviewed in `07-HARDLIGHT-AND-LIGHTING-CONTROL/` |
| `03-mems-microphone-array-and-beamforming.md` | MEMS microphone array and beamforming literacy, applied to Gibberlink decode robustness and directional acoustic sensing |
| `04-what-the-manifold-framework-actually-adds.md` | The honest, bounded case for what this specific monorepo's existing software/conventions add to a from-scratch acoustic-hardware effort |
| `schematic-and-block-diagram.md` | TRL-labeled block diagrams for the Gibberlink node and the levitation bench |
