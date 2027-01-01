---
paper_id: 01-speculative-physics-03
category: speculative-physics
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
original_work_provenance: "Newly synthesized from current action-to-evolution and planar-radion sources; not a Substack rewrite."
---

# Action-Derived Evolution and Physical Time

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope) · [2. Two meanings of time](#2-two-meanings-of-time)
- [3. The result sequence](#3-the-result-sequence)
- [4. What the linearized action gives](#4-what-the-linearized-action-gives)
- [5. What the restricted planar evolution gives](#5-what-the-restricted-planar-evolution-gives)
- [6. What remains open](#6-what-remains-open)
- [7. Claim and evidence register](#7-claim-and-evidence-register)
- [Appendix A — Source register](#appendix-a--source-register) · [Appendix B — Reproduction route](#appendix-b--reproduction-route)
- [Glossary](#glossary) · [Further reading](#further-reading) · [Index](#index) · [Editorial gates](#editorial-gates)

## Abstract

The phrase “action-derived evolution” can refer to several different things.
In this repository, one result derives static Euler–Lagrange equations and
uses a separate relaxation parameter to seek their fixed points. Other,
narrower results address genuine coordinate-time evolution: one certifies a
massless, zero-vector, transversely isotropic planar system; another derives
linearized radion and Maxwell zero-mode waves around a fixed Minkowski
background. These are meaningful and distinct advances, but they do not
derive a single general nonlinear 5D evolution law. The declared relaxation
law and framework-level physical-time obligations remain open. This paper
organizes the results by assumptions and evidence, not by their pillar labels.

## Reader route

Think of an action as a rule for generating field equations. Solving an
equation over space is not automatically the same as predicting how a
physical field changes with time. A computer can also introduce an artificial
iteration parameter to find a solution; that parameter need not represent
clock time. The key is to ask what variables depend on which time, what
equations were varied, and what the tests actually check.

## 1. Question and scope

**Question:** which current repository results derive physical-coordinate-time
behavior from the reduced action, and what remains necessary before a general
framework-level evolution claim is justified?

This paper synthesizes the source-bounded action-to-evolution results recorded
at the pinned revision. It distinguishes Pillars 1130–1138 where relevant,
including the later reassessment of the restricted ADM attempt. It does not
independently rederive every tensor identity, execute the listed test suites,
or assert that the current theory is empirically confirmed.

The canonical status in the pinned source snapshot is the 2026-11-11 v38.9 record in
[`STATUS.md`](../../../../STATUS.md) and
[`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md). Historical test totals
in those files are historical receipts, not fresh execution evidence for this
paper.

## 2. Two meanings of time

### Coordinate time

Coordinate time \(t=x^0\) is the time variable in a Lorentzian spacetime
metric. To claim physical-time evolution, the field equations must contain
time derivatives in this coordinate and the stated initial data must evolve
consistently with constraints.

### Relaxation parameter

A numerical or model evolution may instead introduce a parameter \(\tau\)
that updates a field toward a stationary solution. A field profile can change
with \(\tau\) while the equation being solved is static. Convergence in
\(\tau\) does not by itself establish physical propagation, a causal cone, or
a coordinate-time field equation.

In the repository, the “t” in the legacy/default action-derived relaxation
flow is explicitly a declared relaxation parameter for a static reduced
Euler–Lagrange system. It is not reinterpreted as coordinate time by later
results. The distinction is foundational to reading the sequence below.

## 3. The result sequence

| Result | Main statement in the pinned source | Evidence class | Critical boundary |
|---|---|---|---|
| Pillar 1130, action-derived flow | Reduced circle action is varied; a relaxation flow seeks stationary Euler–Lagrange solutions | Symbolic reduction and executable software checks within stated ansatz | The relaxation law itself is declared, not derived as physical-time dynamics |
| Pillar 1131, off-diagonal reduction identity | Exact symbolic reduction check extends from the diagonal ansatz to a specified non-diagonal ansatz | SymPy identity checks for the named ansatz classes | Not a general arbitrary-metric proof and not physical-time evolution |
| Pillar 1132, ADM scalar attempt | A restricted ADM calculation found a scalar acceleration coefficient | Symbolic, off-shell coefficient analysis | Reassessment (2026-11-03) found fixed flat spectators force the real scalar source to vanish on constraint-compatible solutions; it is not evidence of nonconstant physical propagation |
| Pillar 1135, planar radion certificate | A restricted system has constraint-compatible, nonconstant coordinate-time scalar evolution | Symbolic identities, numerical convergence, independent finite-difference Ricci oracle, negative controls | Massless, zero-vector, transversely isotropic, trivial-circle-bundle planar sector; no general gauge/orbifold/3+1 result |
| Pillar 1137, planar Kasner relations | Exact generalized-Kasner identities on a rolling homogeneous planar-radion branch | Symbolic identity within the branch | Restricted branch; no genericity or stability result |
| Pillar 1138, linearized zero-mode radion–gauge result | Quadratic action gives scalar and two transverse gauge waves, plus longitudinal constraints | Symbolic quadratic expansion and Euler–Lagrange certificate | Linearized around constant-radion Minkowski with zero gauge background; no nonlinear metric backreaction |

This is not a single monotonic ladder to closure. Each row has a different
question, field content, background, and evidence type. A narrow result can
be valid in its declared perimeter while the broader obligation remains open.

## 4. What the linearized action gives

Pillar 1138 starts from the massless Einstein-frame circle action

\[
S=\int d^4x\sqrt{-g}\left[
R-\frac{3}{2}(\partial\psi)^2-\frac{1}{4}\lambda^2e^{3\psi}F_{\mu\nu}F^{\mu\nu}
\right].
\]

It expands around \(g_{\mu\nu}=\eta_{\mu\nu}\), constant
\(\psi=\psi_0+\epsilon\chi\), zero gauge background
\(B_\mu=\epsilon A_\mu\), and dependence on physical time \(t\) and one
spatial coordinate \(x\). With \(Z=\lambda^2 e^{3\psi_0}>0\), the quadratic
matter Lagrangian per transverse area is

\[
\mathcal L^{(2)}=
\frac{3}{2}(\chi_t^2-\chi_x^2)
+\frac Z2\left[E_x^2+A_{y,t}^2+A_{z,t}^2-A_{y,x}^2-A_{z,x}^2\right],
\qquad E_x=A_{x,t}-A_{0,x}.
\]

The radion perturbation multiplying the gauge kinetic coefficient first
contributes beyond this quadratic order. Euler variation therefore yields

\[
\chi_{tt}-\chi_{xx}=0,\qquad
A_{y,tt}-A_{y,xx}=0,\qquad A_{z,tt}-A_{z,xx}=0,
\]

while variation of the temporal and longitudinal potentials yields

\[
\partial_x E_x=0,\qquad \partial_t E_x=0.
\]

The two transverse gauge polarizations and radion have the null principal
symbol \(\omega^2-k^2\). The longitudinal electric field is a spatially and
temporally constant constraint mode in this one-dimensional dependence
class, not an additional local wave. These equations are a linearized
fixed-background result. Metric perturbations and nonlinear gravitational
backreaction are not included in this certificate.

## 5. What the restricted planar evolution gives

Pillar 1135 certifies a separate implementation in
`src/physics/planar_radion/`. Its perimeter is massless (\(m_\phi=0\)),
zero-vector (\(B_\mu=0\)), transversely isotropic, circle-reduced, and assumes
a trivial circle bundle when used as a global truncation. It retains a
dynamical transverse scale and evolves the resulting constrained system in
coordinate time with classical RK4; it does not repurpose the relaxation
parameter.

Its recorded acceptance evidence includes:

1. symbolic identities for pre-gauge metric variation, null-gauge equations,
   constraints, and constraint propagation;
2. numerical evolution from constrained initial data, with spatial
   convergence against exact Bessel and gauge-wave references and separate
   temporal self-convergence;
3. an independently implemented five-dimensional Ricci oracle using
   fourth-order finite differences;
4. six negative controls rejected by the declared gates.

This is stronger than merely observing that a field changes in a numerical
loop, because it combines the field equations, constraints, convergence
checks, an independent geometric check, and negative controls. It remains
finite-window executable evidence in a specific sector. It is not a theorem
of global existence or well-posedness and is not empirical confirmation.

The current status explicitly says that this restricted capability does not
close the framework obligations. Nor does it cover generic polarizations,
vector dynamics, potentials/stabilization, the \(Z_2\) orbifold, or general
5D evolution.

## 6. What remains open

Current canonical status retains:

- `T_RELAXATION_LAW_DECLARED_NOT_DERIVED`: the relaxation law has not been
  derived as a physical law;
- `PHYSICAL_TIME_EVOLUTION_NOT_CERTIFIED`: the general framework-level
  coordinate-time evolution obligation remains open;
- `DELIVERABLES_EARNED_EVOLUTION_LAW_OPEN` with `promotion_ready=False`;
- framework-level `closure_earned=False`.

The 1138 result does provide coordinate-time field equations in its own
linearized zero-mode perimeter; the 1135 result provides a separate
restricted planar coordinate-time system. Neither statement should be
flattened into “no physical-time evolution has been derived anywhere.” The
accurate statement is that specific coordinate-time results exist, while the
broader framework obligation remains uncertified.

The central open work includes extending field content and spatial dependence
without losing constraint compatibility, treating the orbifold consistently,
addressing nonlinear backreaction, connecting the action to the proposed
relaxation law if that law is retained, establishing appropriate well-posedness
results, and comparing any genuinely physical predictions with independent
data. Each item requires its own derivation and evidence packet.

## 7. Claim and evidence register

| Claim | Evidence path | Status | Does not establish |
|---|---|---|---|
| P1138's quadratic action yields radion and transverse Maxwell wave equations in the stated 1+1 dependence class. | `docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`; `src/core/pillar_1129_1168/pillar1138_action_derived_linearized_zero_mode_evolution.py` | Scoped symbolic certificate in repository | Nonlinear evolution, arbitrary backgrounds, orbifold dynamics, or physical confirmation |
| The longitudinal electric mode is constrained in that sector. | Same P1138 sources | Gauss and time-derivative identities checked | A general higher-dimensional gauge constraint analysis |
| P1135 certifies physical-time scalar propagation in a restricted planar sector. | `docs/physics/PLANAR_RADION_DYNAMICS.md`; P1135 certificate and acceptance code | Restricted symbolic/numerical certificate as recorded by current status | Global existence, other sectors, or framework closure |
| The legacy action-derived flow's parameter is physical time. | Current truth layer explicitly says it is not | **Contradicted by source boundary** | No interpretation of the separate coordinate-time results |
| The complete action-to-evolution framework is closed. | Current status says `DELIVERABLES_EARNED_EVOLUTION_LAW_OPEN` and `promotion_ready=False` | **Not established** | A broad closure claim is not supported by these pillars |
| Tests described by historical receipts have just been run for this paper. | No fresh test command was run in this writing pass | **Not claimed** | Historical receipts are not new execution evidence |

## Appendix A — Source register

### Canonical repository sources

| Source | Role |
|---|---|
| [`STATUS.md`](../../../../STATUS.md) | Current v38.9 status and remaining action-to-evolution obligations |
| [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md) | Current reassessments of P1132, P1135, P1138, and framework-level open state |
| [`docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`](../../../../docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md) | P1138 equations, assumptions, result, and focused commands |
| [`docs/physics/PLANAR_RADION_DYNAMICS.md`](../../../../docs/physics/PLANAR_RADION_DYNAMICS.md) | Restricted planar reduction, constraints, checks, and limits |
| [`src/core/pillar_1129_1168/pillar1138_action_derived_linearized_zero_mode_evolution.py`](../../../../src/core/pillar_1129_1168/pillar1138_action_derived_linearized_zero_mode_evolution.py) | Executable certificate for quadratic action expansion and linearized equations |
| [`src/core/pillar_1129_1168/pillar1135_planar_radion_physical_time_certification.py`](../../../../src/core/pillar_1129_1168/pillar1135_planar_radion_physical_time_certification.py) | Fail-closed wrapper for the existing planar acceptance evidence |
| [`src/physics/planar_radion/`](../../../../src/physics/planar_radion/) | Restricted planar implementation and derivation |

### External context

This paper's claims are evaluated against primary repository derivations and
their explicit certificates. Standard ADM and general-relativity references
may help a reader understand constraints and coordinate-time equations, but
they do not independently validate these repository-specific reductions or
certificates. No external source is offered here as endorsement of a UM
physical claim.

## Appendix B — Reproduction route

The P1138 specification lists this focused command from the repository root:

```bash
python -m pytest tests/test_pillar1138_action_derived_linearized_zero_mode_evolution.py \
  tests/test_pillar1137_planar_radion_kasner_relations.py \
  tests/test_action_to_evolution_contract.py \
  tests/test_action_to_evolution_el_mismatch_certificate.py -q
```

For the P1135 acceptance path, inspect the test file and
`TOOLS/checks/run_planar_radion_acceptance.py`; use the exact current commands
and environment from the checked-out source rather than copying historical
receipts. No command output is asserted by this paper as a new run.

## Glossary

- **Action:** an integral functional whose variation yields field equations
  under stated assumptions and boundary conditions.
- **Coordinate time:** a time coordinate appearing in the spacetime metric
  and in the field equations' time derivatives.
- **Constraint:** an equation restricting allowed initial data or states,
  rather than an independent local propagation equation.
- **Euler–Lagrange equation:** the stationarity condition obtained by
  varying a specified action with respect to a field.
- **Linearized result:** equations retained to a stated perturbation order
  about a chosen background.
- **Relaxation parameter:** an iteration variable used to approach a
  stationary solution; it is not physical time unless separately derived.
- **Zero mode:** a field mode independent of the compact extra coordinate in
  the stated reduction.

## Further reading

- [5D foundation and claim boundaries](01-5d-foundation-and-claim-boundaries.md)
- [Orbifold photon zero-mode obstruction](02-orbifold-photon-zero-mode.md)
- [Current master coverage map](../MASTER_COVERAGE_MAP.md)
- [Tier-1 formal perimeter](../../../../proof/TIER_1_FORMAL.md)

## Index

- **Action variation:** [P1138 quadratic equations](#4-what-the-linearized-action-gives)
- **ADM reassessment:** [result sequence](#3-the-result-sequence)
- **Constraints:** [linearized longitudinal sector](#4-what-the-linearized-action-gives); [planar system](#5-what-the-restricted-planar-evolution-gives)
- **Coordinate time:** [distinction from relaxation](#2-two-meanings-of-time)
- **Framework closure:** [open obligations](#6-what-remains-open)
- **P1135:** [restricted planar evolution](#5-what-the-restricted-planar-evolution-gives)
- **P1138:** [linearized zero-mode result](#4-what-the-linearized-action-gives)
- **Relaxation parameter:** [definition and boundary](#2-two-meanings-of-time)

## Editorial gates

**Gate 1 — Source traceability:** the paper names the current status documents,
technical specifications, implementations, and reproducibility route.

**Gate 2 — Epistemic boundaries:** the paper distinguishes static
Euler–Lagrange equations, an artificial relaxation parameter, restricted
coordinate-time results, and framework-level open obligations.

**Gate 3 — Reader clarity:** the result sequence is organized by assumptions,
variables, and evidence classes rather than by a claim of automatic closure.
These are editorial checks only; external review has not occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
