# Self-Healing Grid Technology Survey

**Status:** External prior-art survey, all claims cited to sources
retrieved in this research pass.

## The real technology stack

| Layer | What it does | Real, named examples |
|---|---|---|
| **Fault indicators / sensors** | Detect that a fault has occurred on a distribution feeder segment | Standard utility distribution-automation sensor hardware |
| **FLISR (Fault Location, Isolation, and Service Restoration)** | A documented three-step automated sequence: (1) use fault-indicator data and protective-relay signals to locate the faulted segment, (2) automatically open switching devices that bracket that segment to isolate it, (3) identify alternate supply paths and reclose sectionalizing switches to restore power to unaffected customers — "on a well-configured feeder with automated switches, this entire sequence can complete in under two minutes without dispatcher involvement" | Implemented as a core module (not an add-on) in commercial ADMS platforms including **GE Vernova GridOS**, **Schneider Electric EcoStruxure ADMS**, and **Oracle Utilities Network Management** |
| **ADMS (Advanced Distribution Management System)** | The software platform FLISR runs inside, alongside AI-assisted (but human-confirmed) functions: flagging feeder sections with voltage anomalies that precede insulation failure from AMI (advanced metering infrastructure) interval data (e.g. from Itron or Landis+Gyr meters), evaluating switching-sequence options against load forecasts before a planned outage, and recommending — not automatically executing — further load-transfer optimization after FLISR has restored power via alternate paths | Multiple named commercial platforms, above |
| **Synchrophasors / PMUs (Phasor Measurement Units)** | Wide-area, GPS-time-synchronized measurement of voltage/current phase angles, system frequency, and rate-of-change-of-frequency (ROCOF), enabling fast detection of generation loss and power-flow overload prediction | Standardized/coordinated via **NASPInet** (North American SynchroPhasor Initiative network architecture), per PNNL and NASPI technical documentation |

**Important distinction preserved from the sources:** AI/ML in current
production ADMS deployments is documented as producing **maintenance work
order recommendations** and **switching-plan suggestions evaluated through
a controlled ADMS workflow** — not as autonomously executing novel control
actions outside the FLISR sequence itself. This program does not inflate
that distinction; "self-healing" in this literature means a deterministic,
engineered automated-switching sequence, not an open-ended autonomous AI
controller.

## A real, named deployment case study: AEP Ohio

AEP Ohio's **DACR** (Distribution Automation Circuit Reconfiguration)
program, part of its broader **gridSMART** initiative, is documented with
specific, checkable figures:

- **April 12, 2018:** an equipment issue de-energized the Taylor substation
  in Northeast Columbus, de-energizing 6,083 customers. Per AEP Ohio's own
  published account, the **normal restoration time for this type of outage
  is approximately 83 minutes**; with DACR, **all 6,083 customers had power
  restored in approximately 100 seconds**.
- **Rollout timeline (documented, not estimated):** Phase 1 began in 2011
  (83 circuits, 70 of them in Northeast Columbus); Phase 2 began in 2017
  (255 circuits); a further expansion filed with the Public Utilities
  Commission of Ohio (PUCO) proposed up to 412 additional circuits across
  AEP Ohio's 61-county service territory, with prior DACR investment
  already credited with **preventing 41 million minutes of customer
  interruption** (per AEP Ohio's own public filing announcement).
- This is cited as a single, real, well-documented example of "self-healing
  grid" technology already operating at utility scale in North America
  today — not a future or speculative technology, and not anything
  AxiomZero contributed to or has any affiliation with.

## What this establishes for the rest of this folder

"Self-healing grid" is a mature, actively-expanding utility engineering
discipline with named commercial software platforms and multi-decade
deployment histories at specific, named utilities. AxiomZero's honest
starting point is therefore **literacy and a bounded, small-scale
demonstration/monitoring contribution** (see
`03-grounded-axiomzero-contribution-and-partnership-path.md`), not
"inventing" self-healing grid technology, which already exists and is
already deployed at scale by entities with regulatory authority and
infrastructure ownership AxiomZero does not have.
