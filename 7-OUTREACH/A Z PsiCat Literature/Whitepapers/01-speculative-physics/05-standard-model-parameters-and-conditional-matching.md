---
paper_id: 01-speculative-physics-05
category: speculative-physics
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
original_work_provenance: "Newly synthesized from current parameter audits, source implementations, and foundation reassessment; not a Substack rewrite."
---

# Standard Model Parameters: Conditional Matching, Fits, and Open Derivations

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope)
- [2. An evidence vocabulary for parameter claims](#2-an-evidence-vocabulary-for-parameter-claims)
- [3. Gauge matching and the open alpha-GUT relation](#3-gauge-matching-and-the-open-alpha-gut-relation)
- [4. QCD scale and strong-coupling routes](#4-qcd-scale-and-strong-coupling-routes)
- [5. Weak mixing angle](#5-weak-mixing-angle)
- [6. Flavor and Yukawa parameters](#6-flavor-and-yukawa-parameters)
- [7. What the current evidence supports](#7-what-the-current-evidence-supports)
- [Conclusion](#conclusion)
- [Appendix A — Claim/evidence matrix](#appendix-a--claimevidence-matrix)
- [Appendix B — Reproduction and source register](#appendix-b--reproduction-and-source-register)
- [Glossary](#glossary) · [Further reading](#further-reading) · [Index](#index)
- [Editorial gates](#editorial-gates)

## Abstract

The repository connects Unitary Manifold geometry to Standard Model
parameters through several distinct chains. Current evidence does not justify
describing all of them as first-principles predictions. Some are conditional
identities given a gauge group or matching scheme; some use empirical
boundary inputs; some invert observed masses to fit overlap parameters; and
some software checks test implementation behavior without establishing the
physical derivation. This paper audits four representative areas—gauge
coupling matching, the QCD scale/strong coupling, the weak mixing angle, and
flavor/Yukawa parameters—using the current foundation reassessment as the
status authority.

## Reader route

For any claimed parameter derivation, trace four questions: what is assumed,
what equations or data are inserted, what operation is performed, and what
independent result is predicted. A formula can be exact after assumptions
while the assumptions themselves remain open. A test can verify that code
repeats a calculation without showing that the calculation is a prediction
from the underlying theory.

## 1. Question and scope

**Question:** which current repository claims connect Unitary Manifold
structure to Standard Model parameters, and what evidence class does each
chain actually support?

This paper is a bounded audit, not a complete review of all 208 registered
core pillars, all Standard Model parameters, or every historical manuscript.
It focuses on:

- the proposed \(K_{\rm CS}\alpha_{\rm GUT}=N_c\) relation and orbifold
  gauge matching;
- the reported \(\Lambda_{\rm QCD}\) and \(\alpha_s\) routes;
- the SU(5) boundary value for \(\sin^2\theta_W\) and its low-energy running;
- charged-fermion overlap/Yukawa parameters.

The current source of qualification is the
[foundation reassessment](../../../../docs/TRUTH_LAYER.md#foundation-reassessment),
alongside [`STATUS.md`](../../../../STATUS.md) and
[`FALLIBILITY.md`](../../../../FALLIBILITY.md). Older summaries or registry
labels do not override those current qualifications.

## 2. An evidence vocabulary for parameter claims

| Evidence class | Meaning in this paper | Does not establish by itself |
|---|---|---|
| Algebraic identity | Exact manipulation after named assumptions | That the assumptions describe nature |
| Conditional derivation | A result follows if the gauge group, action, boundary conditions, or matching values are supplied | That those inputs were derived by the framework |
| Empirical input | A measured/reference value is inserted from an external data source | A parameter-free prediction |
| Fit/parameterization | Unknowns are chosen by inverting a formula against observed quantities | Independent prediction of the same quantities |
| Implementation check | Code/tests verify stated formulas, constants, or execution behavior | Correct physical interpretation or first-principles derivation |
| Independent prediction | Parameters are fixed without fitting the target observation, then compared with held-out data | Anything beyond the stated domain, uncertainty, and test |

These labels can coexist in one chain. They should be attached to individual
steps rather than replacing the chain with a single “derived” badge.

## 3. Gauge matching and the open alpha-GUT relation

The current foundation reassessment distinguishes a proposed relation
\[
K_{\rm CS}\,\alpha_{\rm GUT}=N_c
\]
from a result actually derived from the stated five-dimensional action.
It records this relation as **assumed/postulated**, not action-derived. For
the separately specified five-dimensional gauge action, the matching form is
\[
\frac{1}{g_4^2}=\frac{L}{g_5^2}+\tau_0+\tau_L,
\]
where \(L/g_5^2\) is the bulk contribution and \(\tau_0,\tau_L\) are
independent boundary kinetic coefficients. This gives a direct EFT
demonstration that the Chern-Simons-level identity does not determine the
four-dimensional quadratic gauge coupling: a topological coefficient and
the gauge-kinetic normalization are distinct action data. In the convention
\(\alpha_4=g_4^2/(4\pi)\), the matching relation gives
\[
\alpha_4=\frac{1}{4\pi\left(L/g_5^2+\tau_0+\tau_L\right)}.
\]
Thus \(\alpha_{\rm GUT}=3/74\) requires the additional condition
\[
L/g_5^2+\tau_0+\tau_L=\frac{74}{12\pi}.
\]
That condition is not fixed by the Chern-Simons level.

Consequently, a candidate value such as \(\alpha_{\rm GUT}=3/74\) is
conditional on both the proposed relation and the required kinetic
combination. The alternate \((5,6)\) branch with \(K_{\rm CS}=61\) also
leaves a sector-selection question. Neither arithmetic substitution nor a
test of the substitution derives the missing matching condition.

The reassessment cites Carena et al., “Branes and Orbifolds are Opaque”
(arXiv:hep-ph/0207056), as context for boundary kinetic terms. This reference
supports the general EFT motivation for considering such terms; it does not
by itself decide the Unitary Manifold's parameter relation.

## 4. QCD scale and strong-coupling routes

The repository contains multiple routes and descriptions for
\(\Lambda_{\rm QCD}\) and \(\alpha_s\). Their evidence must be inspected
separately:

- The `omega_qcd_phase_b.py` implementation describes a geometric dilaton
  normalization as derived, but the inspected source supplies the
  normalization as an assumption.
- Its AdS/QCD route gives approximately \(194\) MeV, while a distinct RGE
  route reports about \(332\) MeV. The discrepancy is not resolved by
  renaming it a soft-wall systematic without a quantitative derivation.
- In `omega_qcd_phase_b.py`, the RGE route assigns
  `lambda_rge_mev = LAMBDA_QCD_PDG_MEV` in `compare_routes()` (around line
  424), and the module returns the same constant as both the route result and
  comparison value in `full_chain_summary()` (around lines 494–495). That is
  an empirical reference/output assignment, not a parameter-free computation
  of the same value. The truth layer separately records the route as 0% from
  the PDG value; this paper treats that as a provenance concern, not evidence
  of independent prediction.
- Tests that assert the constants \(n_w=5\), \(K_{\rm CS}=74\), and
  \(\alpha_s^{\rm PDG}=0.1179\), or check residuals in the stated routes,
  provide implementation evidence. They do not prove the parameter chain.

The safest current statement is that the repository implements and tests
several candidate calculations and records an unresolved route mismatch.
The value should not be presented as independently predicted until the
normalization, all matching inputs, uncertainty propagation, and held-out
comparison are specified and reproduced without directly assigning the target
reference value.

## 5. Weak mixing angle

The boundary relation
\[
\sin^2\theta_W(M_{\rm GUT})=\frac38
\]
is an algebraic SU(5) identity under the stated group and normalization
assumptions. In the repository's proposed chain, the identification of the
species count \(n_w=5\) with SU(5) is a framework assumption/geometric
motivation, not a uniqueness theorem established by this identity.

The implementation `p4_sin2w_derived_cert.py` also contains a hard-coded
low-energy result near \(0.2313\) and a PDG comparison value. Its docstring
describes RGE evolution, but the inspected certificate does not provide the
matching inputs and executable running needed to reproduce that output from
the boundary identity. The defensible split is therefore:

1. **Conditional algebra:** \(3/8\) at the assumed SU(5) boundary.
2. **Framework mapping:** \(n_w=5\) to SU(5), which needs independent
   justification if claimed as a derivation.
3. **Low-energy value:** requires explicit thresholds, particle content,
   renormalization scheme, boundary data, and a reproducible running
   calculation.
4. **Comparison:** only after those choices are fixed can a PDG comparison
   be treated as a prediction test rather than a coded-in target.

## 6. Flavor and Yukawa parameters

The repository's `docs/YUKAWA_PARAMETERIZATION_AUDIT.md` explicitly states
that nine charged-fermion \(c_L\) values are obtained by inverting an overlap
formula against observed masses. That operation is a fit or parameterization:
the observations are inputs to the inferred \(c_L\) values. Winding-grid
consistency checks and singular-value decompositions can test the internal
mapping, but they do not independently predict the masses used to construct
the parameters.

Relations such as a claimed \(b\)-\(\tau\) correspondence need their own
source chain and quantitative comparison. A claimed relation is not
automatically an out-of-sample prediction. The audit also records remaining
hierarchy and higher-order gaps; those should remain visible when historical
summaries mention broad parameter coverage.

## 7. What the current evidence supports

The current sources support a useful research program: formulate a common
action and matching scheme, identify independent boundary data, separate
topological terms from quadratic kinetic terms, and test whether a
parameter-free chain can survive comparison with external values. They do
not yet support one blanket statement that the listed Standard Model
parameters have been derived from first principles.

To elevate any one parameter chain, the paper or derivation packet should
include:

1. the full action and field normalization;
2. boundary/orbifold conditions and all bulk/boundary kinetic terms;
3. gauge group and matching scale, with a reason these are selected;
4. renormalization scheme, threshold content, and numerical running;
5. a complete list of empirical inputs and fitted quantities;
6. uncertainty propagation and an independent reproduction;
7. a held-out test or explicit falsifier not used to tune the chain.

## Conclusion

The current parameter literature contains identities, assumptions, data
inputs, fits, software, and unresolved calculations. The correct unit of
review is the inference chain, not the parameter label. In particular,
\(K_{\rm CS}\alpha_{\rm GUT}=N_c\) remains postulated in the current
reassessment; the QCD routes disagree and one uses an assigned PDG value; the
weak-angle boundary identity is conditional on SU(5); and charged-fermion
overlap parameters are fitted from observed masses. These distinctions
preserve the work while making its present evidentiary strength reviewable.

## Appendix A — Claim/evidence matrix

| Parameter/claim | Current evidence class | Safe description | Missing for stronger claim |
|---|---|---|---|
| \(K_{\rm CS}\alpha_{\rm GUT}=N_c\) | Postulate; not derived from the stated action | Proposed relation | A derivation fixing the independent quadratic gauge kinetic terms |
| \(1/g_4^2=L/g_5^2+\tau_0+\tau_L\) | Conditional matching formula | Matching under the specified gauge action and boundary terms | A justified choice/value for all coefficients and the compactification setup |
| \(\Lambda_{\rm QCD}\sim194\) MeV | Model-route output | Candidate AdS/QCD route result | Resolved normalization and comparison against alternative routes |
| \(\Lambda_{\rm QCD}\sim332\) MeV | Empirical reference/output assignment in the inspected RGE module | PDG-valued route output | A computation that does not insert the target value |
| \(\sin^2\theta_W=3/8\) at unification | Algebraic identity conditional on SU(5) | SU(5)-boundary value | First-principles gauge-group selection and complete low-energy running |
| Low-energy \(\sin^2\theta_W\sim0.2313\) | Hard-coded implementation output in the inspected certificate | Reported code value | Reproducible matching and RGE run with explicit inputs/scheme |
| Nine charged-fermion overlap \(c_L\) values | Fit/parameterization from observed masses | Inverted overlap parameters | Independent predictions for held-out masses or observables |
| Winding and \(\alpha_s\) unit tests | Software checks | Assertions about constants/formulas/residuals | Physical derivation and independent empirical validation |

## Appendix B — Reproduction and source register

### Repository sources

| Source | Role |
|---|---|
| [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md#foundation-reassessment) | Current gauge-matching counterexample and open \(\alpha_{\rm GUT}\) relation |
| [`src/core/omega_qcd_phase_b.py`](../../../../src/core/omega_qcd_phase_b.py) | Candidate QCD routes, assumptions, and recorded outputs |
| [`src/core/p4_sin2w_derived_cert.py`](../../../../src/core/p4_sin2w_derived_cert.py) | SU(5) conditional boundary identity and low-energy implementation |
| [`docs/YUKAWA_PARAMETERIZATION_AUDIT.md`](../../../../docs/YUKAWA_PARAMETERIZATION_AUDIT.md) | Explicit fit/parameterization classification for charged-fermion overlaps |
| [`tests/test_pillar816_alphas_nlo_winding_audit.py`](../../../../tests/test_pillar816_alphas_nlo_winding_audit.py) | Example of tests for constants, formulas, and route residuals |
| [`STATUS.md`](../../../../STATUS.md) | Current canonical version and evidence-scope language |
| [`FALLIBILITY.md`](../../../../FALLIBILITY.md) | Open problems and corrections to historical claims |

The paper did not run parameter suites. A focused reproduction should first
inspect the source and current test file, then run only the exact parameter
tests relevant to the claim under review. Passing those tests would confirm
their assertions, not the physical derivation.

### External context

| Source | Role | Boundary |
|---|---|---|
| Carena, M., Tait, T. M. P., and Wagner, C. E. M., “Branes and Orbifolds are Opaque,” arXiv:hep-ph/0207056 (2002). [arXiv record](https://arxiv.org/abs/hep-ph/0207056) | General context for boundary-localized gauge kinetic terms in orbifold models | Does not determine the UM's coefficient values or establish its proposed relation |
| Particle Data Group reference values, as named in the repository parameter modules and tests | Empirical comparison inputs | This paper does not independently audit the release/year or full data treatment for every reference value |

## Glossary

- **Boundary kinetic term:** a gauge-field kinetic contribution localized at
  a boundary or brane in an extra-dimensional model.
- **Conditional identity:** a mathematical equality that follows after
  specified assumptions are accepted.
- **Gauge matching:** relation between gauge couplings in theories at
  different dimensions, scales, or effective descriptions.
- **Parameterization:** rewriting observations in terms of model parameters;
  it may be a fit rather than a prediction.
- **Renormalization scheme:** convention for defining and evolving
  scale-dependent parameters.
- **Threshold correction:** change to running/matching when particles or
  fields enter or leave the effective theory.

## Further reading

- [Winding/topology and sector selection](06-winding-topology-and-sector-selection.md)
- [The Walker-Pearson field equations](04-walker-pearson-field-equations-and-reduction.md)
- [Foundation reassessment](../../../../docs/TRUTH_LAYER.md#foundation-reassessment)
- Carena et al., “Branes and Orbifolds are Opaque,” arXiv:hep-ph/0207056.

## Index

| Term | Section |
|---|---|
| Boundary kinetic terms | [Gauge matching](#3-gauge-matching-and-the-open-alpha-gut-relation) |
| Flavor/Yukawa | [Flavor parameters](#6-flavor-and-yukawa-parameters) |
| QCD scale | [QCD routes](#4-qcd-scale-and-strong-coupling-routes) |
| SU(5) | [Weak mixing angle](#5-weak-mixing-angle) |
| Tests versus derivation | [Evidence vocabulary](#2-an-evidence-vocabulary-for-parameter-claims) |

## Editorial gates

**Gate 1 — Source traceability:** the current reassessment, parameter code,
fit audit, test source, and external boundary-term reference are identified.

**Gate 2 — Epistemic boundaries:** assumptions, identities, fits, empirical
inputs, implementation checks, and unresolved derivations remain distinct.

**Gate 3 — Reader clarity:** the paper follows each claim as an inference
chain and states what evidence would be required to strengthen it. These are
editorial checks only; external review has not occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
