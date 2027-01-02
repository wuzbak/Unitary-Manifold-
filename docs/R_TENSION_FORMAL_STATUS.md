# R_TENSION_FORMAL_STATUS.md — Tensor Ratio Calculation and Source Audit

*Unitary Manifold v15.8 — ThomasCory Walker-Pearson, 2026*  
*Document engineering: GitHub Copilot (AI)*  
*Current status: OBSERVATIONAL_COMPARISON_UNVERIFIED; the prior ACT DR6 $r<0.016$ citation does not support that bound.*

---

## Executive Summary

The current implementation returns $r\approx0.0315$ for the declared braided $(5,7)$ inputs with $k_\mathrm{CS}=74$. This is a code output, not by itself a verified physical derivation or observational comparison.

- BICEP/Keck XIII reports $r_{0.05}<0.036$ at 95% confidence (arXiv:2110.00483). The model output's pivot and likelihood conventions have not been reconciled with that limit.
- The prior ACT DR6 $r<0.016$ citation, arXiv:2403.05702, resolves to an unrelated glaucoma-imaging paper. The ACT DR6 spectra/parameters paper arXiv:2503.14452 does not substantiate that tensor bound.
- Therefore the prior ACT-based HIGH_TENSION and observational ARCHITECTURE_LIMIT labels are unverified. No replacement ACT bound is asserted here.
- CMB-S4 remains a future measurement opportunity, not a repair for missing provenance.

The source error and unresolved calculation/pivot questions are recorded here rather than treating repeated repository claims as independent evidence.

---

## 1. Implementation output and unresolved derivation

The current code path computes the following operations:

$$r_\mathrm{bare}=16\epsilon,\qquad
\rho=\frac{2n_1n_2}{k_\mathrm{CS}},\qquad
c_s=\sqrt{1-\rho^2},\qquad
r_\mathrm{code}=r_\mathrm{bare}c_s.$$

For the declared inputs $(n_1,n_2,k_\mathrm{CS})=(5,7,74)$,
$\rho=35/37$ and $c_s=12/37$. The repository's test checks the implemented
identity $r_\mathrm{code}=r_\mathrm{bare}c_s$; that test establishes the
software behavior, not the physical derivation.

The canonical radius is documented in `braided_winding.py` as chosen to
reproduce a level near 74 for a birefringence target; independent selection
of $k_\mathrm{CS}$ is therefore not established by that implementation.
Its projection scan's historical box-volume ratio is not a probability:
boxes are neither clipped nor unioned, and the selected pairs do not use the
stated $n_s$ and $r$ prior ranges as cuts. Statistical significance and
look-elsewhere outputs are withheld. A unique finite sum-of-squares
decomposition does not establish independent selection or a trials factor.
The historical `braided_r_full_derivation` and its WZW/spectrum helpers now
identify their computations as conditional rather than returning a physical
`DERIVED` status. This does not resolve the underlying derivation question.

Earlier versions of this document also displayed
$r_\mathrm{braided}=32N_wc_s/\phi_0^2$ and
$r_\mathrm{SR}[1+\rho^2/(2(1-\rho^2))]^{-1}$. These expressions do not match
the implementation by inspection at the declared values and their relation
to it is unresolved. They are not used here as verified formulas.

**Code:** `src/core/braided_winding.py`, `src/core/inflation.py`  
**Tests:** `tests/test_braided_winding.py`, `tests/test_inflation.py::test_tensor_to_scalar_ratio`

---

## 2. Current Observational Status

| Experiment | Bound / Measurement | Verdict | Reference |
|-----------|---------------------|---------|-----------|
| BICEP/Keck XIII (BK18) | $r_{0.05}<0.036$ (95% CL) | External comparator; pivot/likelihood match unaudited | arXiv:2110.00483 |
| Prior ACT DR6 claim | $r<0.016$ (95% CL) | UNVERIFIED; cited identifier is unrelated | arXiv:2403.05702 is a glaucoma-imaging paper |
| ACT DR6 spectra/parameters | No $r<0.016$ bound established by this source | Not a tensor-limit citation | arXiv:2503.14452 |
| CMB-S4 (projected ~2030) | $\sigma_r \approx 0.003$ | 🔵 DECISION WINDOW | arXiv:1907.04473 |
| LiteBIRD (projected ~2032) | $\sigma_r \approx 0.002$ | 🔵 DECISION WINDOW | arXiv:2202.02773 |

The previously stated ACT DR6 combined bound and factor-of-two comparison are withdrawn from current status pending a valid primary source and pivot/likelihood audit. This does not establish that no other analysis constrains $r$; it establishes that the cited source does not.

---

## 3. Conditional architecture calculation; observational status not certified

Pillars 303 and 396 contain conditional calculations about a target
$r<0.016$; neither proves an architecture limit or an observational tension.
Pillar 308 retains historical synthetic routing labels for compatibility;
they are not observational verdicts, a validated upper-limit analysis, or
authority to change claim status.
Pillar 335 and the observatory daemon now withhold tensor verdicts and
claim-update actions until a published likelihood, pivot, model and uncertainty
are independently checked. Their historical scenario inputs are not
observational evidence.
Pillar 298's former SO tensor routing and checklist likewise retain only
historical scenario context; they do not authorize an observational verdict.
Pillar 349's finite product and assumed Gaussian shape do not establish an
all-orders bound, Bayesian posterior, ACT tension, or instrument verdict.
Pillar 357's scale-dependent power law and uniform log-scale averages are
scenario assumptions, not instrument response functions or a validated
tensor-to-scalar ratio derivation.
Pillar 343's joint verdict is withheld: its Gaussian comparisons are
conditional toy models, and ordering labels do not supply joint likelihoods.
Pillar 366 excludes the tensor inputs from its conditional Gaussian kernels,
withholds Bayesian model evidence, and excludes its old $0.302^\circ$
birefringence prediction because it lies in the registered falsification gap
and conflicts with other prediction sources. It does not resolve that conflict.
Pillar 368 likewise labels its numerical combinations as independent-Gaussian
scenarios and withholds observational conclusions and claim updates.
Pillars 442 and 469 withhold tensor verdicts and proof claims; their SO
sensitivities are historical scenarios. Pillar 442's retained payload hash
identifies local bytes only, not external preregistration. The SOS registry
records no preregistration hash or tensor tripwire for either entry.
Pillar 632 and its Pillar 649 synthesis retain only historical finite-loop
scenarios rather than an irreducibility certificate. The Pillar 391 triage
filter treats the ACT attribution as a source-review gap, not an active
tensor tension or authorization for automatic claim updates.
Pillar 397 no longer labels the tensor output uniquely discriminating or
observationally consistent; its remaining historical discriminant labels
are not an independently verified uniqueness or parameter-independence audit.
Pillar 392's SO rehearsal withholds observational verdicts and its readiness
gate remains blocked. Its linked CMB-S4 joint route now withholds verdicts,
claim updates and unvalidated Gaussian reconstructions of the BK upper limit.
Pillar 764 likewise retains only historical scenario thresholds and
sensitivities; its prior ACT attribution, decision-grade labels and automatic
tensor verdicts are not certified.
The Pillar 346 and Z₂-odd routes do not treat 0.016 as an ACT bound. The
Pillar 376 tensor catalogue entry is unranked and withholds its former
separation and verdict; its other historical entries remain unaudited.
Historical bands, sensitivity numbers, and synthetic scenarios are not
validated likelihoods. Pillar 425's historical readiness inventory likewise
no longer certifies the SO or CMB-S4 comparison or its unexecuted drills.
Pillar 400's $8c_s/N_e$ tensor scenario differs from the separately assigned
0.0315 output and does not establish consistency with BICEP/Keck.
Pillar 535 no longer counts the tensor scenario as a certified architecture
limit or closed NLO gap; its other sprint labels remain historical inventory.
Pillars 529 and 540 retain numerical correction scenarios, not validated
physical NLO calculations or an all-orders dimensional irreducibility proof.
The Pillar 540 7D expression also omits a factor shown in its stated formula.
Pillars 541 and 1012 retain historical branch scenarios without certifying
branch selection: noninteger parity and flux counts are unassessed, not failed
tests or truncated integers. Pillar 1013 therefore withholds its dependent
coherence certificate. Pillar 552's historical manuscript inventory is not
a current submission-ready abstract or Lean verification receipt.
Pillar 303's assumed reduction in kinetic mixing increases its calculated
sound speed, while its separate tensor-r formula decreases r. The relationship
between those formulas and a physical loop calculation is unresolved. Its
linear scenario reaches the target near index 87, below its zero crossing near
176; neither number establishes perturbative breakdown.

Pillars 288, 292 and 396 identify the tensor target as a scenario and do not
issue an observational or P2 falsification verdict from it. Pillar 297 no
longer attributes an unverified independent bound to SPT-3G or treats its
historical routing rules as verified preregistration. Other downstream
consumers still require individual source and status audits.

The implementation currently returns $r\approx0.0315$ from its declared
inputs. Whether this is a physically derived prediction remains separate from
the code's arithmetic and from any external observational classification.

---

## 4. Current honest status classification

| Label | Value |
|-------|-------|
| Epistemic status | IMPLEMENTED_CALCULATION; observational comparison unverified |
| Verified external comparator | BICEP/Keck XIII: $r_{0.05}<0.036$ at 95% CL; pivot/likelihood compatibility unaudited |
| ACT DR6 $r<0.016$ claim | UNVERIFIED; cited arXiv identifier is unrelated |
| Severity | Not assigned; no supported ACT likelihood or matched-pivot analysis |
| Architecture-limit interpretation | Conditional model-internal result only; not an empirical certificate |
| Decision timeline | CMB-S4/LiteBIRD are future experiments; no present ACT conclusion inferred |

---

## 5. What Would Falsify the r Prediction

The prior numeric criterion based on ACT $r<0.016$ is not a current empirical
threshold because its source is invalid. A future comparison requires a
documented primary likelihood, a matched pivot, and a pre-registered
confidence rule.

The implementation's $r\approx0.0315$ output can be evaluated against future
data only after its physical derivation and observational conventions have
been reconciled. The prior hard-coded intervals remain historical, not a
verified current protocol.

LiteBIRD's birefringence test remains separate; no joint probability is
established here for a birefringence and tensor result.

---

## 6. What Referees Should Know

The current source audit changes the appropriate referee statement:

1. **The implementation output is not an empirical result.** The code returns approximately 0.0315 for declared inputs.

2. **The prior ACT DR6 bound is not source-verified.** Its cited arXiv identifier is unrelated; the old HIGH_TENSION label is withdrawn pending a primary source.

3. **The calculation has an internal formula discrepancy.** The code's $r_\mathrm{bare}c_s$ expression and the legacy correction displayed above are not equal at the canonical $\rho$.

4. **The verified external comparator is BK18.** It reports $r_{0.05}<0.036$ at 95% confidence; direct comparison still requires matching the model pivot and likelihood assumptions.

5. **Future experiments remain decision opportunities.** Their role and falsification thresholds must be tied to a verified prediction and a pre-registered data analysis.

---

## 7. Machine-Readable Status

```yaml
r_tension_formal_status:
  version: "v15.8"
  date: "2027-01-01"
  um_prediction: 0.0315
  prediction_scope: "IMPLEMENTATION_OUTPUT_ONLY"
  bicep_keck_r_0_05_95cl_upper: 0.036
  bicep_keck_source: "arXiv:2110.00483"
  bicep_keck_pivot_compatibility: "NOT_AUDITED"
  act_dr6_r_95cl_upper: null
  prior_act_dr6_r_0_016_status: "UNVERIFIED_INVALID_CITATION"
  invalid_prior_citation: "arXiv:2403.05702 is unrelated glaucoma-imaging research"
  observational_tension_status: "UNVERIFIED"
  architecture_limit_scope: "Conditional model-internal calculation; not empirical evidence"
  formula_reconciliation: "OPEN: implementation r_bare*c_s differs from legacy displayed expression"
  falsification_threshold: "REQUIRES_SOURCE_AND_PIVOT_REASSESSMENT"
```

---

## 8. Cross-References

- `3-FALSIFICATION/FALSIFICATION_CONDITIONS.md §F3` — historical threshold; source/pivot reassessment required
- `FALLIBILITY.md` — honest admissions, including this tension
- `docs/GATEKEEPER_SUMMARY.md` — PASS/TENSION/FALSIFIED verdicts
- `docs/CLAIM_MASTER_BOARD.md` — canonical claim registry
- `3-FALSIFICATION/OBSERVATION_TRACKER.md` — live observational status
- `src/core/braided_winding.py` — prediction source code
- `src/core/inflation.py` — inflation module
- `tests/test_inflation.py` — executable verification
- Pillar 303: `src/core/pillar303_wzw_one_loop_r_correction.py` — conditional scenario, loop caveat open
- Pillar 396: `src/core/pillar396_act_r_tension_architecture_limit.py` — conditional scenario, no empirical certificate
