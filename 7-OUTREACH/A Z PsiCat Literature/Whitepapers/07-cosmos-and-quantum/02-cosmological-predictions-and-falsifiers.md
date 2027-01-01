---
paper_id: 07-cosmos-and-quantum-02
category: cosmos-and-quantum
type: original-commissioned-whitepaper
version: 1
title: "Cosmological Predictions and Falsifiers: A Small Evidence Ledger"
date: 2027-01-01
series: "PsiCat Whitepaper v1 · Series/Season One"
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
commissioned_tag: "AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai."
original_work_provenance: "New original whitepaper synthesized from cited repository sources and external primary references; not a rewrite of a Substack piece."
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
---

# Cosmological Predictions and Falsifiers: A Small Evidence Ledger

**PsiCat Whitepaper v1 · Series/Season One**  
**Date:** 2027-01-01  
**Scope:** A bounded review of the repository's scalar tilt, tensor ratio, cosmic-birefringence angle, and CMB amplitude claims.

**AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.**  
**Original-work provenance: New original whitepaper synthesized from cited repository sources and external primary references; not a rewrite of a Substack piece.**

## Table of contents

- [Claim-to-evidence chain](#claim-to-evidence-chain)
- [Compact status ledger](#compact-status-ledger)
- [Explicit falsifiers and uncertainty](#explicit-falsifiers-and-uncertainty)
- [Reproducibility pointers](#reproducibility-pointers)
- [Glossary](#glossary)
- [Source register](#source-register-exact-role-and-limitation)
- [Further reading](#further-reading)
- [Editorial gate certifications](#three-editorial-gate-certifications)
- [Index](#index)

## What this paper can and cannot establish

This is an evidence ledger, not a cosmology result or a claim that the Unitary Manifold (UM) has been observationally confirmed. It reads the checked-out mainline at the revision in the metadata; it makes no claim about remote branches or repository-wide completeness. Repository equations and tests can show what a specified implementation computes. They do not, on their own, establish that the model assumptions describe the sky.

The three numerical claims below are conditional model outputs: \(n_s=0.9635\), \(r=0.0315\), and a birefringence angle \(\beta\) with canonical branches \(0.273^\circ\) and \(0.331^\circ\). Planck and BICEP/Keck provide external observational comparisons under their own likelihood and parameter assumptions. LiteBIRD is a future mission, so its possible test is prospective. None of these distinctions should be collapsed into “confirmed.”

## Claim-to-evidence chain

1. **Declare the model inputs.** The cited source chain uses a selected winding pair \((n_1,n_2)=(5,7)\), \(k_{\rm CS}=n_1^2+n_2^2=74\), and further inflaton/slow-roll and braid-mixing assumptions. `proof/TIER_1_FORMAL.md` explicitly bounds its formal surface to selected 5D geometry and executable checks; it is not a formal proof of these cosmological observables. The selection of \(n_w=5\) remains conditional on its candidate set and boundary-phase rule, rather than a result of the metric ansatz alone.

2. **Trace the scalar tilt.** In `src/core/braided_winding.py`, the code obtains a slow-roll tilt from an effective field value, then reports it for a winding state. `src/core/phi0_closure.py` states the conditional relation \(n_s=1-36/\phi_{0,\mathrm{eff}}^2\); other repository paths encode the resulting value as the constant \(0.9635\). These sources document an implemented model calculation, but the result inherits the selected state, effective-field prescription, slow-roll approximation, and upstream assumptions. It is not a measurement.

3. **Trace the tensor ratio.** For the braided branch, the implementation computes \(r_{\rm eff}=r_{\rm bare}c_s\), where \(c_s\) depends on the braid-mixing input. `src/core/braided_winding.py` and related modules record \(r=0.0315\) for the stated \((5,7)\) inputs. The numeric value is conditional; it is not a tensor detection or a data-derived best fit.

4. **Trace birefringence.** `src/core/litebird_boundary.py` gives \(\beta_{\rm canonical}=0.273^\circ\) for a \((5,6)\) branch and \(\beta_{\rm derived}=0.331^\circ\) for a \((5,7)\) branch. It also lists \(0.290^\circ\) and \(0.351^\circ\) as full-formula values. The first pair is presented elsewhere as the canonical two-branch prediction; the extra values make it important to specify which formula and branch are being tested. Internal bookkeeping does not itself constitute a sky measurement.

5. **Compare like with like.** Planck's scalar-index result and the BICEP/Keck tensor upper limit are observational constraints, not validations of the UM derivation. A quantitative comparison must state the likelihood, pivot scale, nuisance/foreground treatment, and assumed tensor tilt. A future LiteBIRD measurement can test polarization-based claims only after its calibration, foreground, and analysis uncertainties are propagated.

6. **Keep the amplitude issue separate.** A fitted pivot amplitude \(A_s\), the transfer function that maps primordial perturbations to angular spectra, and the acoustic-peak spectrum are different claims. The current truth-layer discussion says observational calibration is not an independent UM amplitude prediction and that the controlled comparison is not a reconstructed UM transfer function. `FALLIBILITY.md` has conflicting dated treatments: its fundamental-observable ledger marks the ×4–7 acoustic-peak deficit as open, while a later historical subsection describes an integrated closure using added transfer ingredients. This paper does not silently resolve that conflict. It treats first-principles amplitude generation and a fully derived, empirically adequate UM transfer chain as open.

## Compact status ledger

| Observable | Repository value and dependency | External comparison | Status and decisive test |
|---|---|---|---|
| Scalar tilt \(n_s\) | \(0.9635\), conditional on the winding/effective-field and slow-roll chain | Planck 2018 reports \(n_s=0.9649\pm0.0042\) (68% interval for the cited base-\(\Lambda\)CDM parameter analysis). The central-value difference is \(0.0014\), about \(0.33\) of that quoted uncertainty. | Numerically compatible, not confirmed. A claimed prediction must survive a fully specified likelihood and independent propagation of model uncertainty; the current repository gives no complete prediction covariance. |
| Tensor-to-scalar ratio \(r\) | \(0.0315\), conditional on the braided \((5,7)\) construction and \(c_s\) | BICEP/Keck's published BK18 result gives \(r_{0.05}<0.036\) at 95% confidence, with Planck and WMAP data in the analysis. | Below the cited upper bound, but not detected and not a precision agreement. Align the model's pivot and tensor-tilt assumptions before treating the comparison as exact. |
| Cosmic birefringence \(\beta\) | Canonical branches \(0.273^\circ\) and \(0.331^\circ\); additional internal values \(0.290^\circ\), \(0.351^\circ\). Repository boundary code gives an admissible interval \(0.22^\circ\)–\(0.38^\circ\), a forbidden gap \(0.29^\circ\)–\(0.31^\circ\), and illustrative \(\sigma_{\rm theory}=0.005^\circ\), \(\sigma_{\rm LiteBIRD}=0.02^\circ\). | No cited external source here establishes a confirmed UM value. JAXA/ISAS describes LiteBIRD as a planned all-sky CMB-polarization mission; that mission description is not a beta-specific performance guarantee. | Prospective and unconfirmed. The primary preregistered rule is unchanged: at \(\ge3\sigma\), \(\beta\) outside \(0.22^\circ\)–\(0.38^\circ\) or inside \(0.29^\circ\)–\(0.31^\circ\) falsifies the braided-winding mechanism. The separate \(0.290^\circ\) GW-radion value is a derivation-path conflict, not an exception or amendment to that rule. |
| \(A_s\) and acoustic peaks | The repository distinguishes Planck-normalized pivot calibration from a predicted absolute spectrum; transfer inputs and code paths differ. | Planck supplies the empirical reference spectrum/parameters, not an UM derivation. | Open at the level relevant here. Do not call a fit or imported transfer prescription a first-principles amplitude prediction. The dated repository record still flags the ×4–7 peak-amplitude issue, while another subsection asserts partial/integrated closure. |

### Explicit falsifiers and uncertainty

- **\(n_s\):** the model must make a preregistered prediction with defined input and theoretical uncertainty, then be compared against a likelihood analysis using the same pivot and parameter conventions. A discrepancy beyond the combined uncertainty would disfavor that specified implementation. The current quoted central-value agreement is only a consistency check; it is not a passed confirmation test.
- **\(r\):** a robust upper bound below the model's predicted value, after pivot conversion and stated tensor-tilt assumptions, would falsify that branch. A future detection inconsistent with \(0.0315\) beyond propagated model and measurement uncertainties would also disfavor it. Merely having \(0.0315<0.036\) is not evidence that \(r\) was measured.
- **\(\beta\):** the primary preregistered rule is unchanged: at \(\ge3\sigma\), a measurement outside the \(0.22^\circ\)–\(0.38^\circ\) admissible interval or inside the \(0.29^\circ\)–\(0.31^\circ\) gap falsifies the braided-winding mechanism. This is a conditional, future-facing rule—not a present result. The separate \(0.290^\circ\) GW-radion value is a real derivation-path conflict to report alongside the registered outcome; it is not an exception, amendment, or reason to defer the primary test. Instrument calibration, foregrounds, estimator construction, and measurement uncertainty still require their own documented treatment.
- **Amplitude and peak shape:** a valid closure requires a single end-to-end transfer calculation, explicit independent inputs, a defined residual/covariance comparison to data, and no fit of the disputed amplitude used as evidence for predicting it. A calibrated \(A_s\) or an imported standard transfer function cannot satisfy that falsifier/closure test by itself.

The internal beta uncertainties are code-level assumptions, not an externally validated mission specification. Nor is there one published, end-to-end covariance connecting the winding, effective-field, braid, transfer, foreground, and calibration uncertainties to these four observables. The stated falsifiers therefore identify what a future test would need to adjudicate; they do not imply present precision or closure.

## Reproducibility pointers

The repository locations below expose inputs, calculations, and selected assertions; they are pointers for a future reproduction, not a claim that this paper executed tests:

- `src/core/braided_winding.py` — conditional \((n_1,n_2)\) prediction and \(r_{\rm eff}=r_{\rm bare}c_s\).
- `src/core/phi0_closure.py` — effective-field tilt relation and closure bookkeeping.
- `src/core/litebird_boundary.py` — beta branches, extra values, nominal interval/gap, and internal uncertainty/covariance choices.
- `src/core/cmb_boltzmann_hierarchy.py` — declared CMB hierarchy inputs; inspect carefully because some are observational normalization inputs.
- `tests/test_inflation_as_5d.py` and `tests/test_unitary_closure.py` — assertions for selected numeric values and internal consistency. These are not empirical likelihood tests.
- `docs/TRUTH_LAYER.md#foundation-reassessment`, `FALLIBILITY.md`, `proof/TIER_1_FORMAL.md`, and `STATUS.md` — current qualification, historical claims/gaps, formal scope, and dated registry context.

No test-execution or fresh external-data-reproduction claim is made here.

## Glossary

- **\(n_s\), scalar spectral index:** tilt of the primordial scalar-perturbation power spectrum.
- **\(r\), tensor-to-scalar ratio:** primordial tensor power divided by scalar power, conventionally quoted at a specified pivot wavenumber.
- **\(\beta\), cosmic birefringence angle:** rotation of linear CMB polarization during propagation; it must be distinguished from instrumental angle calibration and foreground effects.
- **\(A_s\):** scalar primordial power amplitude at a stated pivot; calibrating it to an observed value is not independently predicting it.
- **\(k_{\rm CS}\):** Chern–Simons level used by the repository's winding-sector construction.
- **Falsifier:** an observation that, under predeclared assumptions and uncertainty, would contradict a specified model branch; it is not a retrospective statement of fit.

## Source register: exact role and limitation

### External primary and official sources

1. **Planck Collaboration, “Planck 2018 results. VI. Cosmological parameters,”** *Astronomy & Astrophysics* 641, A6 (2020), [doi:10.1051/0004-6361/201833910](https://doi.org/10.1051/0004-6361/201833910); [arXiv:1807.06209](https://arxiv.org/abs/1807.06209). **Role:** empirical cosmological-parameter comparison, including the cited scalar tilt and standard-model parameterization. **Limitation:** parameter estimates depend on the data combination and \(\Lambda\)CDM likelihood; they do not test the UM derivation or independently prove its assumptions.
2. **BICEP/Keck Collaboration, “Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season,”** *Physical Review Letters* 127, 151301 (2021), [doi:10.1103/PhysRevLett.127.151301](https://doi.org/10.1103/PhysRevLett.127.151301); [arXiv:2110.00483](https://arxiv.org/abs/2110.00483). **Role:** published \(r_{0.05}<0.036\) (95%) upper bound used for the stated comparison. **Limitation:** it is an upper limit, not a detection of the repository value; it reflects its data, foreground model, pivot, and priors and does not by itself establish the UM prediction.
3. **JAXA/ISAS, LiteBIRD mission page**, [official mission overview](https://www.isas.jaxa.jp/en/missions/spacecraft/future/litebird). **Role:** official description of the planned full-sky CMB-polarization mission and its science objective of probing primordial B modes. **Limitation:** it does not certify the repository's beta forecast, its \(0.02^\circ\) illustrative uncertainty, or a guaranteed schedule. LiteBIRD remains a future experiment; no result from it confirms these values.

### Repository evidence and qualification

- `src/core/braided_winding.py`, `src/core/phi0_closure.py`, and `src/core/litebird_boundary.py` define the model-side conditional calculation and beta values.
- `tests/test_inflation_as_5d.py` and `tests/test_unitary_closure.py` check selected constants and internal consistency; they are not external validation.
- `docs/TRUTH_LAYER.md#foundation-reassessment` distinguishes calibrated inputs from reproduced conditional calculations and states the limits of the transfer comparison.
- `FALLIBILITY.md` contains both the open-amplitude ledger and a later historical closure account; the conflict is retained as a qualification, not silently adjudicated.
- `proof/TIER_1_FORMAL.md` defines a scoped mathematical verification surface and warns against upgrading selected executable checks into broad empirical closure.
- `STATUS.md` is a dated registry and implementation record, not a current certificate that the entire theory or every prediction is physically closed.

## Further reading

- [Planck 2018 cosmological parameters](https://doi.org/10.1051/0004-6361/201833910) — read the parameter definition and data combination alongside any \(n_s\) comparison.
- [BICEP/Keck BK18 result](https://doi.org/10.1103/PhysRevLett.127.151301) — inspect the \(r_{0.05}\) convention, foreground model, and upper-limit construction.
- [LiteBIRD official mission overview](https://www.isas.jaxa.jp/en/missions/spacecraft/future/litebird) — mission scope, not a beta-specific performance guarantee.
- [Repository foundation reassessment](../../../../docs/TRUTH_LAYER.md#foundation-reassessment) and [formal-scope entry](../../../../proof/TIER_1_FORMAL.md) — current boundaries on derivation and evidence.

## Three editorial gate certifications

1. **Input-lineage gate — certified for this draft's scope.** The listed model dependencies and missing uncertainty budgets are identified; certification does not certify the physical derivation.
2. **Comparison gate — certified as qualified, not closed.** Observational limits and model outputs are distinguished, and the conflicting amplitude/beta records are disclosed rather than silently reconciled.
3. **Falsifier gate — certified as prospective only.** The pre-registered LiteBIRD primary falsifier is stated unchanged and without treating LiteBIRD as an existing result. Secondary branch-model and forecast conflicts remain visible as separate analysis obligations; they do not weaken or defer the primary rule.

These are editorial safeguards, not additional physics results.

## Index

- **Amplitude, \(A_s\), acoustic peaks** — [Claim-to-evidence chain](#claim-to-evidence-chain); [Compact status ledger](#compact-status-ledger)
- **BICEP/Keck, \(r\)** — [Compact status ledger](#compact-status-ledger); [Explicit falsifiers and uncertainty](#explicit-falsifiers-and-uncertainty)
- **Birefringence, \(\beta\), LiteBIRD** — [Compact status ledger](#compact-status-ledger); [Explicit falsifiers and uncertainty](#explicit-falsifiers-and-uncertainty)
- **Planck, \(n_s\)** — [Compact status ledger](#compact-status-ledger)
- **Reproduction and source limits** — [Reproducibility pointers](#reproducibility-pointers); [Source register](#source-register-exact-role-and-limitation)

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
