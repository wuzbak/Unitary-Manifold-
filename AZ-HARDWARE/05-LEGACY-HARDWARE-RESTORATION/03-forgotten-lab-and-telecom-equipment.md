# Forgotten Lab and Telecom Equipment

**Scope:** Instrument classes that are out of production and no longer
vendor-supported, but remain technically excellent for their original
purpose — "forgotten" in the commercial sense, not in capability.

## Use case 1 — Discontinued precision spectrum analyzers

- **Era/class:** late-1990s/2000s swept-tuned spectrum analyzers that are
  fully out of manufacturer support but remain accurate instruments when
  properly calibrated (a real, well-known category in the test-and-
  measurement secondary market).
- **Restoration need:** manufacturer-discontinued calibration service
  means third-party calibration labs or self-calibration against a
  traceable reference must be identified and verified **before** any use
  in a requirement-bearing measurement (per the Systems Engineering
  Standard's verification-method rule).
- **Named use case:** RF/spectral characterization work in
  `02-DEVICE-TRACKS/01-braided-qubit-coupling-testbed/` bench debugging
  and `04-EXISTING-TECH-SURVEY/superconducting-trapped-ion-qubits.md`-
  adjacent lab work, at a fraction of current new-instrument pricing,
  once a calibration path is confirmed.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 2 — Legacy precision frequency counters and rubidium/GPS-disciplined references

- **Era/class:** surplus frequency counters and rubidium or early
  GPS-disciplined oscillator references, common in the secondary
  instrumentation market, often from decommissioned telecom
  infrastructure.
- **Restoration need:** verifying lock/holdover behavior of the reference
  oscillator against a known-good source, battery/backup-supply
  replacement.
- **Named use case:** a genuinely useful, low-cost precision timebase for
  any bench needing an accurate frequency reference — directly useful,
  for example, to cross-check timing assumptions anywhere a device track
  depends on a stated clock/timebase accuracy.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Use case 3 — Legacy telecom test sets (T1/E1, early VoIP test gear)

- **Era/class:** 1990s–2000s telecom-carrier test equipment, now
  obsolete for carrier-grade use but functionally complete for legacy
  protocol testing or educational demonstration.
- **Restoration need:** battery/backup replacement; honest assessment (as
  in the computing file) of whether the legacy protocol has any current
  relevance before investing restoration time.
- **Named use case:** primarily educational/demonstration, same honest
  caveat as the networking-gear use case in the 80s/90s computing file —
  not forced into an active-use role where none genuinely exists.
- **Sustainability case:** see `04-sustainability-case-and-metrics.md`.

## Vendor and community support reality (read before acquiring any unit in this file)

Unlike current-production instruments, none of the above classes have
active manufacturer support. Acquisition criteria (per `roadmap.md` Phase
0) must specifically check: (a) whether an active enthusiast/professional
community maintains documentation and spare-parts sourcing for the exact
model (this varies enormously by model and must be checked individually,
not assumed), and (b) whether a realistic third-party or self-calibration
path exists. A unit failing both checks should not be acquired for any
use case requiring stated measurement accuracy, regardless of how
technically excellent its original specification was.
