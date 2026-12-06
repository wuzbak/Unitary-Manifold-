# Schematic and Block Diagram — Computational Chips

Every diagram below is TRL-labeled. Nothing here is a fabrication schematic;
these are software/system block diagrams for the near-term path in
`grounded-concept-and-near-term-path.md`.

## Diagram A — Step 1: Torus-vs-mesh NoC simulation (TRL 1→2, software only)

```
                 +-----------------------------------+
                 |  Product 44 (axiomzero-weave)      |
                 |  real 5-worker / 32-node scheduler |
                 |  perceive->ground->recall->reason  |
                 |  ->challenge->reconcile->record     |
                 +------------------+------------------+
                                    |
                                    | extract real producer/consumer
                                    | dependency graph (already exists)
                                    v
                 +-----------------------------------+
                 |  NoC topology simulator (new,      |
                 |  software-only, this repo's own    |
                 |  simulation conventions or Booksim2)|
                 |                                     |
                 |   [ Topology A: Torus ]  vs         |
                 |   [ Topology B: Mesh/Tree baseline ]|
                 +------------------+------------------+
                                    |
                                    v
                 +-----------------------------------+
                 |  Report: latency / throughput per   |
                 |  topology, for the REAL Product-44  |
                 |  workload. No physical hardware.    |
                 +-----------------------------------+
```

TRL of each box: Product 44 = existing (TRL per its own README); simulator =
new, TRL 1 until written; report = TRL 2 once the simulator exists and runs.

## Diagram B — Step 2: Existing VQE on real cloud QPU (TRL 2→3, no new hardware)

```
   +---------------------------+        +---------------------------------+
   | src/quantum/kk_vqe.py     |        | Product 31                        |
   | (existing, classically    |------->| az-braided-qubit-ansatz-studio    |
   | simulated 3-qubit VQE)    |        | (existing, TRL-2 cloud export)    |
   +---------------------------+        +----------------+------------------+
                                                          |
                                                          v
                                          +------------------------------+
                                          | Real cloud QPU backend        |
                                          | (e.g. IBM Quantum free tier,  |
                                          | or paid IonQ/Quantinuum)      |
                                          +---------------+----------------+
                                                          |
                                                          v
                                          +------------------------------+
                                          | Measured energy splitting ΔE  |
                                          | reported AS A LAB RESULT ONLY |
                                          | -- NOT claimed as LiteBIRD /  |
                                          | cosmological verification.    |
                                          +------------------------------+
```

This completes an item already marked "Planned" in
`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §6. No purchase required beyond
possible cloud-QPU credits.

## Diagram C — TRL 0 aspirational sketch (conceptual only, explicitly not a build target)

```
   [ TRL 0 — CONCEPTUAL SKETCH ONLY. NOT A DESIGN. NOT SIMULATED.
     NOT COSTED. NOT SCHEDULED. DO NOT FABRICATE FROM THIS DIAGRAM. ]

   Vacuum-channel        Tantala (Ta2O5)         TaOx
   transistor stage  --> photonic waveguide  --> memristive
   (real device class,   stage (real device      element stage
   Han/Meyyappan 2017,    class, real published   (real device class,
   NOT reproduced here)   research, NOT             NOT reproduced here)
                          reproduced here)

   Each stage above names a REAL, independently published class of device.
   No electrical, optical, or thermal interface between the three stages
   has been designed, simulated, or costed. This sketch exists only to
   record that these three real technology classes are the literature-
   survey target in Step 3 of grounded-concept-and-near-term-path.md, and
   to visually distinguish that survey target from the three inputs'
   specific (unverified) "toroidal co-processor" numbers, which are not
   reproduced in this diagram and are not endorsed by it.
```

## What is deliberately absent from this file

No donut/torus-shaped physical diagram, no ceramic/vacuum-tube wiring
diagram, no 50 nm gap / 5 µm ring dimensioned schematic, and no FPGA-ring
pinout diagram appear here. None of those were derived from a real
simulation, citation, or vendor datasheet in this pass; drawing them here
would visually imply a design maturity that does not exist. If any of those
are produced in the future, they belong in a new file that itself passes
the TRL/claim-class check in `00-FOUNDATIONS/epistemic-status-and-trl-
ladder.md` before being added.
