---
title: AxiomZero Open Science Portal
emoji: 🌌
colorFrom: blue
colorTo: indigo
sdk: static
pinned: true
license: other
short_description: Source portal and repository status links
tags:
  - physics
  - kaluza-klein
  - open-science
  - unitary-manifold
  - axiomzero
  - portal
---

# AxiomZero Open Science Portal — Hugging Face source

This directory contains static portal source and a repository-maintained list
of Hugging Face links for the AxiomZero ecosystem. It is not an account-wide
inventory and does not establish that any linked Space is currently deployed,
running, owned by a particular account, or in parity with axiomzerospc.org.

The page resolves one GitHub `main` commit, then reads both
`9-INFRASTRUCTURE/um_live_status.json` and `12-AZ-IP/IP_REGISTRY.json` at
that immutable revision. The catalog links each registry entry to the same
revision and displays the recorded status date and commit. Those values are
not a live CI result, deployment health check, or scientific confirmation.
Fetch and validation errors are displayed as unavailable, not replaced with
cached success-shaped values. The repository's
[`hf-spaces/README.md`](../README.md) describes the shared commit-pinned
reader and its limits.

## Links recorded in this source

The entries below are links and descriptions retained in this portal source;
verify each destination, account owner, current revision, and runtime
independently before describing it as live.

| Listed destination | Source description |
|-------|-------------|
| [az-portal](https://huggingface.co/spaces/axiomzero/az-portal) | This portal — hub for all spaces |
| [oracle-space](https://huggingface.co/spaces/axiomzero/oracle-space) | Grand Synthesis Engine + OX Alpha |
| [cmb-calc-space](https://huggingface.co/spaces/axiomzero/cmb-calc-space) | CMB Calculator + Birefringence + KK Mass |
| [axiom-apps](https://huggingface.co/spaces/axiomzero/axiom-apps) | Products 01–10 |
| [az-tools](https://huggingface.co/spaces/axiomzero/az-tools) | Products 11–20 + Tools |
| [vqe-sandbox](https://huggingface.co/spaces/axiomzero/vqe-sandbox) | Quantum VQE + Fermi–Hubbard |
| [az-os](https://huggingface.co/spaces/axiomzero/az-os) | AxiomOS · Terra-OS · Lithos-OS |
| [az-ip](https://huggingface.co/spaces/axiomzero/az-ip) | IP Registry & Fingerprint Browser |
| [um-knowledge-dataset](https://huggingface.co/datasets/axiomzero/um-knowledge-dataset) | RAG knowledge base dataset |

*AxiomZero Technologies & Consulting, SPC — UBI 606 239 876*
*Theory: ThomasCory Walker-Pearson · Code: GitHub Copilot (AI)*
