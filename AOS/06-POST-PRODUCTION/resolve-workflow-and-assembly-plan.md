# Post-Production Workflow — DaVinci Resolve Studio

## Media management

- **Ingest:** Copy both camera bodies' BRAW files from CFast/NVMe media to
  the field backup drive the same day as the shoot, before reformatting
  any card. Maintain two copies (field backup + RAID master) until the
  project is fully delivered.
- **Proxy generation:** Generate optimized media / proxies for Camera B's
  120fps 2.8K BRAW footage immediately on ingest — editing native 120fps
  BRAW without proxies will be slow on most field laptops.
- **Folder structure on the 24 TB RAID-5 master archive:**
  `/AOS-Footage/<ShootDate>/<CameraA|CameraB>/<SceneOrCue>/...` mirroring
  the shot list's cue numbering in `03-PRE-PRODUCTION/shot-list-and-timecode-log.csv`.

## Sync & organization

- Sync Camera A / Camera B / Zoom H6 audio using the shared timecode jam
  (see `03-PRE-PRODUCTION/crew-and-equipment/camera-package.md` and
  `03-PRE-PRODUCTION/crew-and-equipment/audio-package.md` for the field
  sync protocol) or, if timecode jam sync is unavailable on a given day, a
  hand-clap/slate sync per take.
- Build bins by Movement (I–VII), matching the 7-movement structure, with
  a dedicated "Tribal Voices" and "Valley Voices" bin for interview
  selects, consistent with `02-SCRIPT/script-v2-development-105min.md`.

## Assembly order (recommended)

1. Rough-assemble each Movement independently against its target runtime
   (15 minutes) before attempting a full-film cut.
2. Cut interview selects first, letting the Tribal- and Valley-Voice
   segments set the emotional/informational backbone; place PsiCat VO
   afterward, at the structural hinges specified in the script — PsiCat
   should never talk over an interview subject's own words.
3. Hold every observational shot of labor to the "observational hold rule"
   from the treatment: do not cut away before a physical unit of work
   completes.
4. Color: establish a single LUT/grade pass per location-lighting
   condition (pre-dawn mist, workshop interior, overcast field, blue
   hour) rather than grading shot-by-shot, to keep the film's visual
   language consistent across the long production window.

## Review & consent checkpoints

- Before locking any cut containing Tribal participants or footage from
  Tribal land, route it back through the Cultural Department review step
  in `00-ADMINISTRATION/consultation-protocol.md` — do not treat "picture
  lock" as reached until that review is complete.
- Before locking any cut containing a named interview subject, give them
  the opportunity to review their own segment (per the release forms in
  `09-RELEASES-AND-CLEARANCES/01-people/`).

## Deliverables checklist (fill in as the project nears completion)

- [ ] Picture-locked master (ProRes 422 HQ or DNxHR HQX, per festival specs)
- [ ] Mixed/mastered audio (stereo + optional 5.1, per festival specs)
- [ ] Closed captions / subtitle file
- [ ] Festival screener (H.264, per submission specs)
- [ ] EPK materials (see `../08-DISTRIBUTION/epk-template.md`)
