# Schematic and Block Diagram — Isolated Monitoring Demonstration

**Status:** TRL 1 planning diagram; no physical build. Depicts only
Contribution 1 from `03-grounded-axiomzero-contribution-and-partnership-
path.md` — the sole physical-hardware item this track proposes.

```
 [Bench AC source, e.g. isolation transformer or bench power supply]
   - NEVER connected to utility mains/grid circuit (GRIDAZ-R1)
                |
                | isolated AC test circuit
                v
 [Local voltage/frequency sensing]
   - GPS/NTP-disciplined timestamp reference [DESIGN TBD]
   - microcontroller ADC channel(s) [DESIGN TBD]
                |
                v
 [Logging software — Product-28-pattern, same as
  06-AUTOMOTIVE-APPLICATIONS/02-fleet-diagnostics-and-sensor-retrofit.md]
   - timestamped append-only store
   - phase/frequency drift comparison, logged honestly
                |
                v
 [Human-reviewed report]
   - literacy/demonstration output only
   - explicitly NOT claimed as PMU-grade or NASPInet-compliant
```

## What this diagram does not show

No connection point to any utility transmission or distribution asset is
shown or proposed anywhere in this diagram — none exists. No FLISR,
ADMS, or DACR-equivalent control logic is proposed; those remain
utility-owned commercial systems (file 01) outside this program's scope.
