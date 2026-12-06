# Existing Tech Survey — Superconducting / Trapped-Ion Qubits

**Status:** Literature/product survey.

## Current state of the art

- **Superconducting qubits** (IBM, Google, Rigetti): cloud-accessible,
  typical T₂ coherence times on the order of ~100 µs on recent devices,
  native two-qubit gate times on the order of tens to a few hundred
  nanoseconds. IBM Quantum offers a free-tier cloud access path.
- **Trapped-ion qubits** (IonQ, Quantinuum): longer coherence times and
  all-to-all connectivity; Quantinuum has published demonstrations with
  several dozen qubits. Typically requires paid cloud credits rather than
  a free tier.
- **Topological (Majorana) qubits** (Microsoft Quantum): an active research
  program targeting intrinsically error-protected qubits; as of this
  survey, not yet broadly cloud-accessible for third-party circuit
  execution. Any claim of direct technical alignment between this
  repository's braid structure and Microsoft's specific hardware roadmap
  requires citing Microsoft's own published materials directly — not
  inferred from shared terminology ("braiding," "topological").

## Relevance to this repository

This is the literature backing Track 01's near-term step (run the existing
VQE ansatz on a real cloud QPU) and the honest boundary statement in
`03-COMPUTATIONAL-CHIPS/README.md` regarding
`docs/TOPOLOGICAL_HARDWARE_ALIGNMENT.md` §3.3's Majorana/SO(74) claim: a
shared integer label is not evidence of shared underlying physics, and no
publicly available Microsoft Majorana-qubit result has been checked against
this repository's specific predictions.
