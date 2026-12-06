# Track 03 — Schematic and Block Diagram

```
  +-------------------+     +-------------------------+
  | Pd/D electrolysis  | --> | Calibrated calorimeter   |
  | cell (+ Pd/H       |     | (Seebeck or isoperibolic) |
  | control cell)      |     +-----------+---------------+
  +-------------------+                 |
           ^                            v
           |                 +-------------------------+
           |                 | Product 28 calorimetry    |
           +---------------- | console (data logging,    |
    power supply, gated      | COP calculation)           |
    by admissibility_checker +-------------------------+
    .py BEFORE power-on
```

Every arrow into the cell (power, electrolyte, gas handling) must pass the
admissibility/thermal-runaway check before this diagram's power-supply box
is ever energized. This diagram is a planning aid, not a build instruction;
no bill of materials or exact voltage/current setpoint is specified here.
