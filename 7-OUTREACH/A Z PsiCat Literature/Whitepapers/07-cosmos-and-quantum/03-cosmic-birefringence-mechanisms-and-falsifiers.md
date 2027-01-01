---
paper_id: 07-cosmos-and-quantum-03
category: cosmos-and-quantum
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
original_work_provenance: "Newly synthesized from repository birefringence derivations, prediction records, and falsifier documents; not a Substack rewrite."
---

# Cosmic Birefringence: Mechanisms, Sectors, and Falsifiers

*PsiCat Whitepaper v1 · Series/Season One*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*

## Table of contents

- [Abstract](#abstract) · [Reader route](#reader-route)
- [1. Question and scope](#1-question-and-scope)
- [2. What polarization rotation means](#2-what-polarization-rotation-means)
- [3. The repository's Chern-Simons route](#3-the-repositorys-chern-simons-route)
- [4. Isotropic branches and model-dependent values](#4-isotropic-branches-and-model-dependent-values)
- [5. Anisotropic holonomy extension](#5-anisotropic-holonomy-extension)
- [6. Falsification rules and source conflicts](#6-falsification-rules-and-source-conflicts)
- [7. Evidence register](#7-evidence-register)
- [Conclusion](#conclusion)
- [Appendix A — Quantitative checks](#appendix-a--quantitative-checks)
- [Appendix B — Reproduction route and sources](#appendix-b--reproduction-route-and-sources)
- [Glossary](#glossary) · [Further reading](#further-reading) · [Index](#index)
- [Editorial gates](#editorial-gates)

## Abstract

Cosmic birefringence is a rotation of the linear polarization direction of
light during propagation. The repository connects a Chern-Simons
axion-photon coupling to an accumulated rotation angle, records two primary
sector values, gives a separate model-dependent radion pair, and proposes an
anisotropic holonomy modulation. These are related but not interchangeable
claims. This paper separates the standard mechanism, repository model paths,
testable predictions, and internal numerical inconsistencies. It does not
present any prediction as an observed confirmation.

## Reader route

Think of a polarized photon as carrying an orientation angle. A coupling to a
changing pseudoscalar field can rotate that angle as the photon travels. The
key questions are what field is changing, how the coupling is normalized,
which calculation path sets the predicted angle, and what measurement would
distinguish or disfavor the model.

## 1. Question and scope

**Question:** what polarization-rotation mechanisms and predictions does the
repository actually record, and how should a reader distinguish them?

This is a source-grounded map, not an independent cosmological parameter fit,
instrument forecast, or validation of the Unitary Manifold. It covers:

- the Chern-Simons rotation formula in the inflation module;
- the canonical primary/shadow predictions in the falsification record;
- the separate Goldberger-Wise/radion calculation path;
- the P118 anisotropic holonomy model and its implementation-level forecast;
- conflicting or insufficiently reconciled sensitivity and falsifier
  statements that require steward resolution before they are broadcast as one
  settled result.

There is prior AxiomZero work on these polarization effects. The main source
trail is the repository's [birefringence clarification](../../../../3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md),
the CMB-prediction section in the [monograph source](../../../../6-MONOGRAPH/arxiv/paper.tex),
and the original [Post 85 dual-sector article](../../../substack/posts/post-085-dual-sectors-5-6-and-5-7.md)
and its [PsiCat rewrite](../../Articles/article-107-post-085-dual-sectors-5-6-and-5-7.md).
Those works discuss CMB polarization rotation as cosmic birefringence and
trace the \((5,6)\)/\((5,7)\) sector values; the clarification additionally
separates canonical FTUM values from the model-dependent GW-radion path.

No earlier repository source or available Git history defines the exact label
“Aersian polarization”; it appears in this collection only as an unresolved
name supplied for investigation. The prior references above do not define an
“Aersian” effect. The separate [geometric-twist tunneling hypothesis](04-geometric-twist-and-quantum-tunneling-hypothesis.md)
records one possible nearby research question but does not adopt that name.
Neither paper asserts that “Aersian” is a synonym for cosmic birefringence.

## 2. What polarization rotation means

For linear polarization, a rotation by angle \(\alpha\) mixes the measured
\(E\)- and \(B\)-mode components. A useful small-angle picture is that a
uniform rotation can generate parity-odd cross-correlations such as \(TB\)
and \(EB\). Instrument angle calibration, foreground emission, and
frequency-dependent propagation effects must be distinguished from a
frequency-independent cosmological signal.

The general Chern-Simons mechanism cited in the repository uses an
interaction proportional to
\[
\mathcal{L}_{\mathrm{CS}} =
\frac{g_{a\gamma\gamma}}{4}\,\varphi F_{\mu\nu}\widetilde F^{\mu\nu}.
\]
For a spatially uniform field along the line of sight, the repository writes
\[
\beta = \frac{g_{a\gamma\gamma}}{2}\,|\Delta\varphi|,
\]
with the precise sign convention depending on field and propagation
definitions. This is a general mechanism equation; the value of \(\beta\)
still requires a justified coupling and field excursion.

Feng et al. (2006) discuss CMB polarization rotation from a Chern-Simons
coupling and analyze then-available WMAP/BOOMERANG data. That paper provides
historical mechanism and observational-method context. It does not test the
repository's later predicted values or establish their origin.

## 3. The repository's Chern-Simons route

The repository's `src/core/inflation.py` records the line-of-sight relation
and implements `birefringence_angle(g_agg, delta_phi)`. The calculation maps a
chosen coupling and field displacement to an angle. It does not by itself
derive the coupling, the displacement, or the cosmological history from
independent data.

The relevant inference chain should be audited in separate links:

1. **Interaction:** specify the \( \varphi F\widetilde F \) term and
   normalization.
2. **Field history:** determine \(\Delta\varphi\) for the stated cosmological
   solution and endpoints.
3. **Coupling:** state how \(g_{a\gamma\gamma}\) is derived, selected, or fit.
4. **Propagation:** integrate along the line of sight and define the sign,
   angle convention, and source/observer endpoints.
5. **Observation:** infer a rotation while modeling calibration and
   foreground systematics.

The repository contains functions and records at these stages, but a
code-path existence is not the same as independent verification of every
link. The source-to-observable chain and its assumptions must be traced for
each particular number.

## 4. Isotropic branches and model-dependent values

The preregistration lists two primary canonical values:
\[
\beta_{\rm primary}\simeq 0.331^\circ,\qquad
\beta_{\rm shadow}\simeq 0.273^\circ.
\]
It gives an admissible interval \([0.22^\circ,0.38^\circ]\) and a forbidden
inter-sector interval \([0.29^\circ,0.31^\circ]\) under its canonical FTUM
\(\Delta\varphi\) path. These are repository preregistration claims, not
measured values.

Two external Planck-era analyses report positive isotropic estimates near
these values: Minami and Komatsu (2020) report
\(0.35^\circ\pm0.14^\circ\) (68% confidence), while Eskilt and Komatsu
(2022), using Planck PR4 and WMAP, report
\(0.342^\circ{}^{+0.094^\circ}_{-0.091^\circ}\) (68% confidence) for their
baseline. These estimates are statistically broad and analysis-dependent.
The papers address polarization-angle calibration and foreground modeling;
their results are not free of methodological/systematic assumptions. They
are consistent with some repository values but do not distinguish the
canonical branches or identify the proposed mechanism.

The same preregistration separately records a model-dependent
Goldberger-Wise/radion path with values near \(0.351^\circ\) and
\(0.290^\circ\). It explicitly notes that the latter lies near the canonical
gap boundary. The canonical pair and the radion pair must not be collapsed
into one prediction set. The exact interpretation of a measurement near
\(0.290^\circ\) is path-dependent and requires precision sufficient to
adjudicate the relevant model and systematic assumptions.

The repository also contains older or broader threshold language. For
example, `3-FALSIFICATION/FALSIFICATION_CONDITIONS.md` includes a table with
outer bounds \(0.07^\circ\) and \(0.50^\circ\), then describes the narrower
\([0.22^\circ,0.38^\circ]\) interval as a combined viable-sector window.
The source does not make these statements interchangeable. Publication
metadata should use the current canonical rule and should link the exact
preregistration and status rationale.

## 5. Anisotropic holonomy extension

P118 in `src/core/anisotropic_birefringence.py` proposes a direction-dependent
\[
\beta(\hat n)=\beta_0[1+\delta(\hat n)],\qquad
\delta(\theta,\phi)=A_{E2}\cos\phi\sin\theta,
\]
with \(A_{E2}=0.05\). The module defines an E3 amplitude constant of \(0.03\),
but the displayed sky-modulation and forecast functions use the E2 amplitude
only; this paper does not treat the E3 contribution as implemented. The module
sets \(\beta_0=0.351^\circ\), attributes the pattern to E2/E3 spatial
holonomies, and describes the effect as achromatic. The \(0.351^\circ\)
baseline is the separate GW-radion path, not either canonical
\(0.331^\circ/0.273^\circ\) value. The anisotropic forecast inherits that
radion-path choice. These are the module's model definitions and claims; they
are not independent observation.

The implementation provides functions for a sky map, angular power, and a
LiteBIRD sensitivity estimate. Its docstring says the dipole is borderline
detectable at SNR around \(0.5\), but the executable routine computes
\(0.351^\circ\times0.05=0.01755^\circ\) and divides by
\(0.001\ {\rm rad}=0.0573^\circ\), yielding SNR about \(0.31\) and
`detection_feasible=False`. If instead the \(0.02^\circ\) value recorded
elsewhere in the repository is used, the same amplitude gives SNR about
\(0.88\), still below the routine's threshold of one. The function output
thus differs from its docstring, and the input sensitivity differs from the
repository's other forecast value. The forecast's statistical interpretation,
instrument noise model, sky coverage, foreground treatment, and multi-mode
estimator need an independently documented derivation before the SNR is used
as an instrument-performance claim.

A null anisotropy result would constrain this particular modulation model;
the P118 module itself says it would not falsify its isotropic \(\beta_0\).
That is distinct from the separate canonical isotropic falsification rule.

## 6. Falsification rules and source conflicts

The preregistered primary rule is controlling and unchanged: a measurement
outside \([0.22^\circ,0.38^\circ]\) or inside \([0.29^\circ,0.31^\circ]\), at
\(\geq3\sigma\), falsifies the braided-winding mechanism. The separate
\(\beta<0.07^\circ\) and \(\beta>0.50^\circ\) thresholds in
`3-FALSIFICATION/FALSIFICATION_CONDITIONS.md` are additional listed kill
conditions, not replacements for the preregistration. Older summaries with
different significance wording, including the \(>1\sigma\) statement in
`3-FALSIFICATION/BIG_QUESTIONS.md`, are documentation conflicts to correct;
they do not revise the registered primary rule. `docs/TRUTH_LAYER.md` also
identifies this test as the primary falsifier. LiteBIRD is future evidence,
not current confirmation.

Before publication, several details need to remain visible:

- The preregistered primary \(\beta\) values and the secondary radion values
  arise from different derivation paths.
- `3-FALSIFICATION/FALSIFICATION_CONDITIONS.md` includes additional outer
  thresholds and derived interpretations that are not identical to the
  preregistration's narrower table.
- The repository also lists \(\beta<0.07^\circ\) and \(\beta>0.50^\circ\) at
  \(3\sigma\) as kill conditions. These are not numerically identical to the
  narrower window rule; the distinction must remain explicit.
- P118 uses \(0.001\) rad (\(0.0573^\circ\)) and computes SNR \(\sim0.31\);
  repository records elsewhere use \(\sigma_\beta\sim0.02^\circ\), and the
  preregistration quotes \(\pm0.007^\circ\) for the predicted sectors. These
  are different quantities and scopes, not one shared instrumental error bar.
- LiteBIRD's primary public science goal is a CMB polarization survey for
  primordial gravitational waves. Its mission sensitivity specifications are
  not automatically a direct uncertainty on a birefringence angle. The
  repository's \(0.02^\circ\), \(0.001\)-rad, and preregistered sector
  uncertainties need a dedicated
  estimator/forecast source and harmonized scope.

This paper keeps the secondary derivation and forecast conflicts visible, but
does not treat them as exceptions to, or reasons to defer, the primary
preregistered falsification. Broadcast surfaces should state the registered
rule as controlling and identify secondary paths and forecast uncertainties
separately.

## 7. Evidence register

| Claim | Evidence class | Main source | Does not establish |
|---|---|---|---|
| A Chern-Simons coupling can rotate CMB polarization in the cited model. | Established mechanism in external literature; repository equation implementation | Feng et al. (2006); `src/core/inflation.py` | The UM coupling, field history, or its predicted angle |
| Canonical values \(0.331^\circ\) and \(0.273^\circ\) are preregistered. | Repository prediction/preregistration | `3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md` | Independent derivation, a current measurement, or external acceptance |
| A radion path yields variants around \(0.351^\circ\) and \(0.290^\circ\). | Model-dependent repository calculation as documented | Same preregistration addendum; `3-FALSIFICATION/FALSIFICATION_CONDITIONS.md` | Equivalence to the canonical path or a unique parameter-free prediction |
| Planck-era analyses report nonzero rotation estimates near the predicted range. | External data analysis | Minami & Komatsu (2020); Eskilt & Komatsu (2022) | A detection of the repository's mechanism, freedom from all systematics, or a discriminating test of the two canonical values |
| P118 defines an E2/E3 anisotropic modulation model. | Implemented model definition | `src/core/anisotropic_birefringence.py` | That the holonomies exist or the modulation is observed |
| P118's docstring SNR around \(0.5\) matches the executable forecast. | **Not supported by its displayed constants**; the routine returns about \(0.31\) and `detection_feasible=False` | P118 constants and `litebird_sensitivity_forecast()` | A trustworthy instrument forecast without a corrected, independently documented estimator |
| LiteBIRD has established the repository's prediction. | **Not established** | Future mission; official mission paper | Any present empirical confirmation |

## Conclusion

The repository contains a standard Chern-Simons rotation mechanism, multiple
model paths to specific angles, and an anisotropic extension. They should be
presented as distinct claims with separate assumptions and test criteria.
The main positive scientific statement is conditional: if the specified
coupling, field history, and sector selection are correct, they imply
testable polarization signatures. The values remain predictions, and source
conflicts and the P118 forecast arithmetic need resolution before a unified
public summary is treated as settled.

## Appendix A — Quantitative checks

Using the P118 module's own values:
\[
0.001\ {\rm rad}\times\frac{180^\circ}{\pi}\simeq0.0573^\circ,
\qquad
0.351^\circ\times0.05=0.01755^\circ,
\qquad
\frac{0.01755^\circ}{0.0573^\circ}\simeq0.306.
\]
This arithmetic check does not validate whether \(0.001\) rad is the
appropriate per-mode LiteBIRD uncertainty or whether a map-level estimator
would produce the same SNR. It only demonstrates that the module's stated
inputs do not directly yield its stated approximate SNR of \(0.5\).

## Appendix B — Reproduction route and sources

### Repository sources

- [`src/core/inflation.py`](../../../../src/core/inflation.py): Chern-Simons
  rotation relation and associated functions.
- [`3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md`](../../../../3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md):
  earlier four-value map separating the sector and field-displacement axes.
- [`6-MONOGRAPH/arxiv/paper.tex`](../../../../6-MONOGRAPH/arxiv/paper.tex):
  earlier CMB prediction paper, including the coupling and sector-angle
  formulas.
- [`7-OUTREACH/substack/posts/post-085-dual-sectors-5-6-and-5-7.md`](../../../substack/posts/post-085-dual-sectors-5-6-and-5-7.md):
  original dual-sector article describing the \((5,6)\) and \((5,7)\)
  polarization predictions.
- [`7-OUTREACH/A Z PsiCat Literature/Articles/article-107-post-085-dual-sectors-5-6-and-5-7.md`](../../Articles/article-107-post-085-dual-sectors-5-6-and-5-7.md):
  PsiCat rewrite of Post 85; editorial presentation, not an independent
  derivation.
- [`src/core/anisotropic_birefringence.py`](../../../../src/core/anisotropic_birefringence.py):
  P118 sky modulation, constants, and sensitivity routine.
- [`3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md`](../../../../3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md):
  primary/shadow predictions and model-dependent addendum.
- [`3-FALSIFICATION/FALSIFICATION_CONDITIONS.md`](../../../../3-FALSIFICATION/FALSIFICATION_CONDITIONS.md):
  broader falsifier table and radion-path caveat.
- [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md): current primary
  falsifier framing and repository qualifications.
- [`3-FALSIFICATION/EXTERNAL_VALIDATION_LEDGER.md`](../../../../3-FALSIFICATION/EXTERNAL_VALIDATION_LEDGER.md):
  repository-recorded observational comparisons; its Planck PR4 + WMAP
  estimate is attributed to Eskilt and Komatsu (2022).
- [`STATUS.md`](../../../../STATUS.md): canonical current repository status.

The arithmetic in Appendix A was checked directly from the constants and
formula shown in P118. No instrument simulation or full test suite was run
for this paper.

### External context

| Source | Role | Boundary |
|---|---|---|
| Feng, B., Li, M., Xia, J.-Q., Chen, X., and Zhang, X. (2006), “Searching for CPT Violation with CMB Data from WMAP and BOOMERANG,” *Physical Review Letters* 96, 221302. [doi:10.1103/PhysRevLett.96.221302](https://doi.org/10.1103/PhysRevLett.96.221302) | Example of the Chern-Simons polarization-rotation mechanism and an early CMB analysis | Does not evaluate or endorse the UM prediction |
| Minami, Y. and Komatsu, E. (2020), “New Extraction of the Cosmic Birefringence from the Planck 2018 Polarization Data,” *Physical Review Letters* 125, 221301. [arXiv:2011.11254](https://arxiv.org/abs/2011.11254) | Reports \(\beta=0.35^\circ\pm0.14^\circ\) (68% CL), accounting jointly for cosmic rotation and detector-angle miscalibration | An observational hint with substantial uncertainty; not a mechanism identification or confirmation |
| Eskilt, J. R. and Komatsu, E. (2022), “Improved Constraints on Cosmic Birefringence from the WMAP and Planck Cosmic Microwave Background Polarization Data,” *Physical Review D* 106, 063503. [doi:10.1103/PhysRevD.106.063503](https://doi.org/10.1103/PhysRevD.106.063503); [arXiv:2205.13962](https://arxiv.org/abs/2205.13962) | Reports a Planck PR4 + WMAP baseline \(\beta=0.342^\circ{}^{+0.094^\circ}_{-0.091^\circ}\) (68% CL) | Depends on foreground, calibration, and analysis choices; does not identify the UM mechanism |
| LiteBIRD Collaboration (2022), “Probing Cosmic Inflation with the LiteBIRD Cosmic Microwave Background Polarization Survey,” [arXiv:2202.02773](https://arxiv.org/abs/2202.02773) | Official mission concept and survey scope | Mission sensitivity is not by itself a birefringence-angle forecast for the repository's estimator |

## Glossary

- **Birefringence:** a difference in propagation of polarization components
  that rotates the orientation of linearly polarized light.
- **Chern-Simons coupling:** an interaction involving a pseudoscalar and
  \(F_{\mu\nu}\widetilde F^{\mu\nu}\), which can produce polarization
  rotation.
- **E/B modes:** parity-even and parity-odd components used to describe CMB
  linear polarization.
- **Isotropic rotation:** a sky-independent rotation angle, the monopole
  component in a spherical-harmonic description.
- **Anisotropic rotation:** a direction-dependent polarization rotation map.
- **Preregistration:** a dated record of predictions and decision rules made
  before the relevant measurement; it is not evidence that the prediction is
  correct.

## Further reading

- [Cosmological predictions and falsifiers](02-cosmological-predictions-and-falsifiers.md)
- [Cosmology and quantum claims](01-cosmology-quantum-claims-and-tests.md)
- [LiteBIRD beta preregistration](../../../../3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md)
- [Falsification conditions](../../../../3-FALSIFICATION/FALSIFICATION_CONDITIONS.md)
- [Prior birefringence clarification and derivation paths](../../../../3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md)
- [Post 85: dual sectors (5,6) and (5,7)](../../../substack/posts/post-085-dual-sectors-5-6-and-5-7.md)

## Index

| Term | Section |
|---|---|
| Anisotropic holonomies | [Anisotropic extension](#5-anisotropic-holonomy-extension) |
| Chern-Simons | [Repository mechanism](#3-the-repositorys-chern-simons-route) |
| Falsifier | [Falsification rules](#6-falsification-rules-and-source-conflicts) |
| Isotropic prediction | [Branches](#4-isotropic-branches-and-model-dependent-values) |
| LiteBIRD | [Falsification rules](#6-falsification-rules-and-source-conflicts) |
| SNR arithmetic | [Appendix A](#appendix-a--quantitative-checks) |

## Editorial gates

**Gate 1 — Source traceability:** mechanism, branches, anisotropic model,
preregistration, falsifier sources, and external context are named separately.
The numerical comparison was checked against the cited repository equations,
P118 constants, and the publisher/primary preprint records.

**Gate 2 — Epistemic boundaries:** repository predictions, implementation
outputs, external mechanism literature, future measurements, and empirical
confirmation are not conflated.

**Gate 3 — Reader clarity:** the paper explains the mechanism, gives a
step-by-step inference chain, and makes local inconsistencies visible rather
than hiding them. These are editorial checks only; external review has not
occurred.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
