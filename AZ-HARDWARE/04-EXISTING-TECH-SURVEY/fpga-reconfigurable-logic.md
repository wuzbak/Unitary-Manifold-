# Existing Tech Survey — FPGAs / Reconfigurable Logic

**Status:** Literature/product survey. No board has been purchased for this
program.

## Current state of the art (general, not repo-specific)

- FPGAs remain the standard reconfigurable-logic platform for custom
  digital hardware prototyping without full-custom ASIC fabrication costs.
- Modern parts (e.g. AMD Kria SoM family, Intel/Altera Agilex, Lattice
  ECP5/Nexus) combine programmable logic with hardened ARM cores and, in
  higher-end parts, dedicated AI/tensor acceleration blocks.
- Heterogeneous multi-FPGA clusters linked over Ethernet or low-latency
  SPI/LVDS links are a real, established pattern in both commercial
  (networking, HPC accelerators) and hobbyist/research contexts.
- Torus and mesh interconnect topologies for multi-node compute are
  mainstream HPC architecture (IBM Blue Gene/L 3D torus, Cray Gemini) —
  independent of and unrelated to this repository's compact-dimension
  "torus" (see `03-COMPUTATIONAL-CHIPS/what-doesnt-work-and-why.md`
  Pattern 1).

## Relevance to this repository

The one legitimate near-term use identified in this program is the torus-
vs-mesh NoC simulation in
`03-COMPUTATIONAL-CHIPS/grounded-concept-and-near-term-path.md` Step 1 —
a software simulation, not a board purchase. A physical multi-FPGA cluster
remains a TRL 0–1 idea in this program: real and buildable in general, but
not yet justified, costed, or scoped specifically for this repository's
workloads.

## What would need to be true before a board purchase is justified

1. The NoC simulation (Step 1) produces a result worth validating on real
   hardware.
2. A specific, scoped workload (not a numerology-driven one) is identified
   that a multi-FPGA cluster would run.
3. A real, vendor-quoted bill of materials is produced — not the
   unverified ~$1,350 figure that appeared in an ungrounded chip-idea
   input.
