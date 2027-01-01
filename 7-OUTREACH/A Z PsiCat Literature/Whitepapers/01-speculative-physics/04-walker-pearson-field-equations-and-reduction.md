---
paper_id: 01-speculative-physics-04
category: speculative-physics
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
original_work_provenance: "Newly synthesized from the repository's historical field-equation statement and current action-reduction sources; not a Substack rewrite."
---

# The Walker-Pearson Field Equations: Legacy Form, Action Reduction, and Evidence

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope)
- [2. Names, fields, and assumptions](#2-names-fields-and-assumptions)
- [3. The historically named equation](#3-the-historically-named-equation)
- [4. The current action-derived system](#4-the-current-action-derived-system)
- [5. What changed and why it matters](#5-what-changed-and-why-it-matters)
- [6. Evidence register and limits](#6-evidence-register-and-limits)
- [7. Reproduction route](#7-reproduction-route)
- [Conclusion](#conclusion)
- [Appendix A — Variation checkpoints](#appendix-a--variation-checkpoints)
- [Appendix B — Source register](#appendix-b--source-register)
- [Glossary](#glossary) · [Further reading](#further-reading) · [Index](#index)
- [Editorial gates](#editorial-gates)

## Abstract

“Walker-Pearson field equations” is a historical repository name, not a label
that by itself establishes a derivation. The repository records an older
four-dimensional equation and a later, more tightly specified Einstein-frame
system obtained by reducing a corrected five-dimensional Kaluza-Klein ansatz.
This paper places the two forms side by side, identifies their differing
terms, and traces the evidence boundary. The current action-derived equations
are conditional on the stated zero-mode ansatz and action; they are not an
empirical confirmation or a general nonlinear physical-time solution.

## Reader route

The central question is not whether two equations look similar. It is whether
each term follows from one stated action, field definition, metric frame, and
variation. Read the historical formula as a record of what the repository
named, then follow the current action and its Euler-Lagrange equations. The
comparison shows why the old name should not be used to imply that the older
formula is the currently derived system.

## 1. Question and scope

**Question:** what does the repository currently support about the equations
called “Walker-Pearson field equations,” and how do those equations relate to
the current Kaluza-Klein action reduction?

This paper compares repository statements and their declared evidence. It
does not independently reproduce every tensor calculation, certify arbitrary
five-dimensional metrics, or establish that the framework describes nature.
It distinguishes:

- a historical equation written in `1-THEORY/UNIFICATION_PROOF.md`;
- the corrected zero-mode reduction and field equations recorded in current
  implementation/status sources;
- separate restricted coordinate-time results and their limits.

The formal-core boundary remains the one in
[`proof/TIER_1_FORMAL.md`](../../../../proof/TIER_1_FORMAL.md): executable
algebraic checks cover their stated assertions, not every manuscript claim.

## 2. Names, fields, and assumptions

The five-dimensional metric is decomposed into a four-dimensional metric
\(g_{\mu\nu}\), a vector \(B_\mu\), and a scalar \(\phi\), with compact
coordinate \(y\). The corrected ansatz recorded by the current action
implementation is

\[
G_{AB} =
\begin{pmatrix}
g_{\mu\nu}+\lambda^2\phi^2 B_\mu B_\nu & \lambda\phi^2B_\mu\\
\lambda\phi^2B_\nu & \phi^2
\end{pmatrix},
\qquad \partial_y g_{\mu\nu}=\partial_y B_\mu=\partial_y\phi=0.
\]

The \(y\)-independence condition is a zero-mode truncation. It is an
assumption, not a conclusion that all higher-dimensional modes are absent in
nature. The Einstein-frame variables in the repository are
\[
g^E_{\mu\nu}=\phi\,g_{\mu\nu},\qquad \psi=\ln\phi,\qquad F_{\mu\nu}=2\partial_{[\mu}B_{\nu]}.
\]

The baseline action has no scalar potential; an optional \(U(\psi)\) appears
in the implementation's more general form. The equations below use
Lorentzian contractions with \(g_E\). Symbols and coefficients are
frame-dependent: equations written in another frame or with another
normalization must be transformed before term-by-term comparison.

## 3. The historically named equation

`1-THEORY/UNIFICATION_PROOF.md` records the following as the
Walker-Pearson field equation:

\[
G_{\mu\nu}
+\lambda^2\left(H_{\mu\rho}H_\nu{}^\rho-\frac14g_{\mu\nu}H_{\rho\sigma}H^{\rho\sigma}\right)
+\alpha R\phi^2g_{\mu\nu}
=8\pi G_4 T_{\mu\nu}.
\]

The historical text identifies \(\lambda H=F\) in its discussion and also
lists a gauge equation and a scalar evolution expression. Those statements
describe the earlier repository formulation;
their presence in a manuscript is not evidence that the displayed system
follows from the corrected action below. In particular, the equation above
uses an Einstein tensor, a separate \(\alpha R\phi^2g_{\mu\nu}\) term, and an
external \(T_{\mu\nu}\). Each feature needs an action and a consistent
variation if it is to be claimed as action-derived.

The repository's later reassessment does not retain this expression as the
current action-derived equation. It records that the corrected reduction is
in Einstein frame, has no free nonminimal \(\alpha\) term, uses the
\(\phi^3\)-weighted gauge kinetic term, and includes radion stress in the
metric equation. This is a scope and derivation correction, not a claim that
the older formula has been experimentally falsified.

## 4. The current action-derived system

Under the corrected ansatz and zero-mode reduction, the repository records the
Einstein-frame Lagrangian density, up to the stated total derivative, as

\[
\mathcal{L}_E=
R_E-\frac32\,g_E^{\mu\nu}\partial_\mu\psi\,\partial_\nu\psi
-\frac14\lambda^2\phi^3F_{\mu\nu}F^{\mu\nu}-U(\psi).
\]

Here \(U=0\) in the massless baseline. Varying the specified action gives the
following system in the repository's conventions:

\[
R^E_{\mu\nu}
-\frac32\partial_\mu\psi\,\partial_\nu\psi
-\frac12\lambda^2\phi^3
\left(F_{\mu\alpha}F_\nu{}^\alpha-\frac14g^E_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right)
-\frac12U g^E_{\mu\nu}=0,
\]
\[
\nabla^E_\mu\!\left(\lambda^2\phi^3 F^{\mu\nu}\right)=0,
\]
\[
3\Box_E\psi-\frac34\lambda^2\phi^3F_{\mu\nu}F^{\mu\nu}
-\frac{dU}{d\psi}=0.
\]

The baseline gauge equation has no external source current. A source or
additional matter sector would require a separately stated action and
consistent coupling; it cannot be silently imported from the older
expression. The metric equation is shown in trace-reversed form, which is
why it is not written with the historical \(G_{\mu\nu}\) on its left side.

The implementation also defines a relaxation flow for approaching solutions
of these equations. Its parameter \(t\) is explicitly not identified with
physical coordinate time. The later P1135 planar-radion certificate and P1138
linearized radion-gauge result are separate, restricted coordinate-time
results; neither promotes the full nonlinear system or derives the
relaxation law.

## 5. What changed and why it matters

| Question | Historical named form | Current action-derived record |
|---|---|---|
| Metric frame and curvature | Written using \(G_{\mu\nu}\) and \(R\) | Einstein-frame metric \(g_E\) and \(R_E\) |
| Gauge kinetic structure | Maxwell-shaped term in \(H\), with \(\lambda H=F\) stated in the historical text | \(\phi^3F^2\) coupling in the reduced action and its metric/gauge/scalar equations |
| Scalar contribution to metric equation | A separate \(\alpha R\phi^2g_{\mu\nu}\) term | Radion kinetic stress appears from varying the reduced action; no free \(\alpha\) term |
| Matter/current | An external \(T_{\mu\nu}\) and source current are written | The baseline reduced vacuum action has no such external source |
| Evolution variable | Legacy scalar-flow notation includes \(t\) | The relaxation parameter is not physical time; P1135/P1138 are separate restricted coordinate-time results |

These are not cosmetic edits. A field equation is defined by the action,
variables, frame, and variation that produce it. A match in one tensor
structure does not establish that the entire historical expression follows
from the current five-dimensional action.

The standard Kaluza-Klein literature provides useful context for how a
higher-dimensional metric decomposes into lower-dimensional gravity, a gauge
field, and a scalar, and for how compactification assumptions enter that
reduction. It does not evaluate the Unitary Manifold's specific ansatz or
validate its claims. Overduin and Wesson's review is cited for this general
background only.

## 6. Evidence register and limits

| Claim | Evidence class | Source | Boundary |
|---|---|---|---|
| The repository historically used the name “Walker-Pearson field equations” for the displayed \(G_{\mu\nu}\) expression. | Repository text | `1-THEORY/UNIFICATION_PROOF.md` | A historical statement is not proof of derivation |
| A corrected zero-mode reduction gives an Einstein-frame action with radion and \(\phi^3F^2\) terms. | Conditional derivation and scoped symbolic implementation | `src/core/action_derived_flow.py`; `docs/TRUTH_LAYER.md` | Depends on the corrected ansatz, zero-mode truncation, frame choice, and declared action |
| The current metric, gauge, and scalar equations are the Euler-Lagrange system for that action in the repository's conventions. | Implemented equations and repository derivation record | `src/core/action_derived_flow.py`; `docs/TRUTH_LAYER.md` | Not a general arbitrary-metric proof or empirical confirmation |
| The legacy relaxation parameter is physical time. | Contradicted by the current source boundary | `src/core/action_derived_flow.py`; `docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md` | Separate restricted coordinate-time certificates do not establish framework-wide evolution |
| The complete nonlinear five-dimensional theory is closed. | Not established | `STATUS.md`; `docs/TRUTH_LAYER.md`; `FALLIBILITY.md` | Full-sector, orbifold, backreaction, relaxation-law, and empirical obligations remain distinct |

The action-derived flow's equation system is not the same evidence class as a
numerical trajectory. Tests can check implementation identities and named
assertions; they do not prove that the ansatz is physically realized. The
current canonical status is v38.9 (2026-11-11). Its test receipts have
separate scopes and are not a whole-repository clearance.

## 7. Reproduction route

Read the action and equation implementation together with the reassessment:

- [`src/core/action_derived_flow.py`](../../../../src/core/action_derived_flow.py)
- [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md)
- [`docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`](../../../../docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md)
- [`STATUS.md`](../../../../STATUS.md)

The related focused test command includes the P1135 and P1138 certificates:

```bash
python -m pytest \
  tests/test_pillar1138_action_derived_linearized_zero_mode_evolution.py \
  tests/test_pillar1137_planar_radion_kasner_relations.py \
  tests/test_pillar1135_planar_radion_physical_time_certification.py \
  tests/test_action_to_evolution_contract.py \
  tests/test_action_to_evolution_el_mismatch_certificate.py -q
```

See also [`FALLIBILITY.md`](../../../../FALLIBILITY.md) for the recorded P1135
scope and evidence boundary. This command was not run while preparing this
whitepaper. The command checks
the named tests, not the general field equations or physical correctness.

## Conclusion

The historical name and the current action-derived system should be kept
distinct. The repository now records a more explicit Einstein-frame
zero-mode reduction with its radion, gauge, and metric equations, while
retaining open obligations on the broader theory. The defensible result is
the scoped derivation under its stated assumptions—not a blanket claim that
all equations carrying the Walker-Pearson name are established physical law.

## Appendix A — Variation checkpoints

For the metric variation, the scalar term contributes
\[
\frac32\partial_\mu\psi\,\partial_\nu\psi
-\frac34g^E_{\mu\nu}(\partial\psi)^2
\]
to the Einstein equation before trace reversal. The Maxwell term contributes
\[
\frac12\lambda^2\phi^3
\left(F_{\mu\rho}F_\nu{}^\rho-\frac14g^E_{\mu\nu}F^2\right).
\]
The four-dimensional Maxwell stress is trace-free, so its tensor structure is
unchanged by trace reversal. The potential contributes the usual metric
proportional term. These checkpoints make explicit why the scalar stress and
the coefficient of the gauge term cannot be omitted when comparing the two
forms.

Variation with respect to \(B_\nu\) gives the weighted Maxwell equation
\(\nabla^E_\mu(\lambda^2\phi^3F^{\mu\nu})=0\). Variation with respect to
\(\psi\), using \(\phi=e^\psi\), differentiates \(\phi^3\) and yields the
factor \(3/4\) multiplying the gauge invariant \(F^2\) in the scalar
equation. These are checks on the stated reduced action, not an independent
proof that the reduction applies outside its ansatz.

## Appendix B — Source register

### Repository sources

| Source | Role |
|---|---|
| [`1-THEORY/DERIVATION.md`](../../../../1-THEORY/DERIVATION.md) | Five-dimensional starting action and KK ansatz |
| [`1-THEORY/UNIFICATION_PROOF.md`](../../../../1-THEORY/UNIFICATION_PROOF.md) | Historical named equation and legacy scalar/gauge statements |
| [`src/core/action_derived_flow.py`](../../../../src/core/action_derived_flow.py) | Corrected zero-mode action and implemented Euler-Lagrange equations |
| [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md) | Foundation correction, evidence class, and current open obligations |
| [`proof/TIER_1_FORMAL.md`](../../../../proof/TIER_1_FORMAL.md) | Formal evaluation perimeter and verification scope |
| [`docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md`](../../../../docs/physics/ACTION_TO_EVOLUTION_LINEARIZED_ZERO_MODE.md) | Restricted P1138 coordinate-time result and limits |
| [`STATUS.md`](../../../../STATUS.md) | Current canonical version, scope, and test-receipt qualifications |

### External context

| Source | Role in this paper | Does not establish |
|---|---|---|
| J. M. Overduin and P. S. Wesson, “Kaluza-Klein Gravity,” *Physics Reports* 283 (1997), 303–378. [doi:10.1016/S0370-1573(96)00046-4](https://doi.org/10.1016/S0370-1573(96)00046-4) | General background on Kaluza-Klein approaches, compactification, and dimensional reduction | That the Unitary Manifold's specific equation, coefficients, or physical interpretation are correct |

## Glossary

- **Einstein frame:** a field parametrization in which the four-dimensional
  Ricci scalar has its canonical gravitational coefficient.
- **Euler-Lagrange equation:** a field equation obtained by varying a stated
  action with respect to a field.
- **Kaluza-Klein reduction:** decomposition of a higher-dimensional theory
  under assumptions about the extra coordinate and retained modes.
- **Radion:** the scalar degree of freedom associated here with the size of
  the compact dimension.
- **Trace reversal:** an algebraic rearrangement between Einstein-tensor and
  Ricci-tensor forms of a metric equation.
- **Zero mode:** a field component independent of the compact coordinate in
  the stated truncation.

## Further reading

- [5D foundation and claim boundaries](01-5d-foundation-and-claim-boundaries.md)
- [Action-derived evolution and physical time](03-action-derived-evolution-and-physical-time.md)
- [Foundation reassessment](../../../../docs/TRUTH_LAYER.md#foundation-reassessment)
- Overduin and Wesson, “Kaluza-Klein Gravity,” cited above for general context.

## Index

| Term | Section |
|---|---|
| Action reduction | [Current action-derived system](#4-the-current-action-derived-system) |
| Einstein frame | [Names and assumptions](#2-names-fields-and-assumptions) |
| Historical equation | [The historically named equation](#3-the-historically-named-equation) |
| Radion | [Names and assumptions](#2-names-fields-and-assumptions) |
| Relaxation versus physical time | [Current action-derived system](#4-the-current-action-derived-system) |
| Trace reversal | [Current action-derived system](#4-the-current-action-derived-system) |

## Editorial gates

**Gate 1 — Source traceability:** the historical formula, corrected reduction,
current equation implementation, status corrections, and external context are
separated and linked.

**Gate 2 — Epistemic boundaries:** the paper distinguishes historical naming,
conditional derivation, implementation checks, restricted physical-time
results, and empirical confirmation.

**Gate 3 — Reader clarity:** the comparison is organized by assumptions,
variables, and terms rather than treating similar notation as proof of
equivalence. These are editorial checks only; external review has not
occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
