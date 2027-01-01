---
paper_id: 07-cosmos-and-quantum-01
category: cosmos-and-quantum
type: original-commissioned-whitepaper
version: 1
title: "Cosmology and Quantum Claims: What is Calculated, Measured, and Still Open"
date: "2027-01-01"
series: "Series/Season One"
whitepaper: "PsiCat Whitepaper v1"
commissioned: "AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai."
original_work_provenance: "Newly synthesized from cited repository sources; not a Substack rewrite."
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
source_scope: "checked-out mainline"
external_sources: "separate reference register; independent literature, not endorsement or UM validation"
review_status: "author self-check complete; independent internal editorial review pending"
external_peer_review: "not yet performed"
---

# Cosmology and Quantum Claims: What is Calculated, Measured, and Still Open

**PsiCat Whitepaper v1 · Series/Season One**  
**Date:** 2027-01-01  
**Commissioned tag:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.

> **Scope of this paper.** This is an evidence-boundary entry paper for readers
> encountering cosmology and quantum claims in the Unitary Manifold repository.
> It is not a claim that the framework is a completed theory of everything, a
> new empirical discovery, or a substitute for independent peer review.

---

## Table of contents

- [Why this distinction matters](#why-this-distinction-matters)
- [A five-minute model](#1-a-five-minute-model)
- [Cosmology: calculations and measured data](#2-cosmology-calculations-and-measured-data)
- [Cosmic birefringence and LiteBIRD](#3-cosmic-birefringence-and-litebird)
- [Astronomy modules](#4-astronomy-modules-empirical-rescaling-versus-derivation)
- [Quantum foundations](#5-quantum-foundations-analogy-simulation-and-derivation)
- [Claim/status/evidence table](#claim-status-evidence)
- [Falsifiers and open obligations](#7-falsifiers-and-open-obligations)
- [Reproducibility pointers](#8-reproducibility-pointers)
- [Glossary](#glossary)
- [Source register and further reading](#appendix-a-exact-source-register)

<a id="why-this-distinction-matters"></a>
## Why this distinction matters

The repository uses “cosmology” for three different kinds of work:

1. **Measured cosmology:** Planck 2018, BICEP/Keck, and other external data.
2. **Cosmological calculation:** formulas and numerical routines derived from
   assumptions inside the repository.
3. **Future tests:** preregistered measurements that have not yet been made.

Quantum language uses a similar mix. A finite-difference test of a Python
object is not the same as a quantum-field-theoretic derivation. A formal
symbolic identity is not the same as empirical confirmation. An analogy
between entanglement and geometry is not a derivation of ER=EPR.

This paper follows that boundary from the opening example to the final
falsification list. It also keeps a strict provenance rule: the account below
is newly synthesized from the checked-out repository mainline. It is **not**
presented as a rewrite of a Substack post or as a recovery of the same
editorial work from another publication format.

### Mainline and remote-branch scope

The worktree visible to this synthesis exposes local `main` and `origin/main`;
the origin remote also exposes 1,163 remote branch refs. No open-PR query
returned a PR to reconcile. This paper therefore grounds itself in the
checked-out mainline and the cited canonical files. It does **not** claim that
only two branches exist and does **not** assert that parallel work on remote
branches is absent. Remote branches have not been comprehensively ingested or
reconciled, and unmerged branch work is not treated as canonical.

---

<a id="1-a-five-minute-model"></a>
## 1. A five-minute model

The Unitary Manifold starts with a five-dimensional Kaluza–Klein metric. It
adds a compact fifth dimension and a radion field, then asks which 4D
cosmological and particle observables emerge.

The repository’s strict formal entry point is deliberately narrower than the
outreach narrative. `proof/TIER_1_FORMAL.md` describes the isolated 5D
Kaluza–Klein ansatz, the executable algebra and numerical checks. Its
admonition is explicit: passing those assertions verifies only their own
scope, not every manuscript claim. The metric, ansatz, and remaining
action-to-observable obligations are listed in
[`proof/TIER_1_FORMAL.md`](../../../../proof/TIER_1_FORMAL.md).

The most useful first question is therefore:

> Given this metric and these assumptions, what follows algebraically,
> what is merely a numerical calculation, what has been measured, and what
> has not yet been measured?

### Stepwise logic

**Step 1 — Choose an ansatz.** The repository defines a 5D metric with a
4D metric, a vector field, and a radion field.

**Step 2 — Reduce dimensions.** Integrate or algebraically reduce over the
compact fifth direction to obtain a restricted 4D or lower-dimensional system.

**Step 3 — Select a topological sector.** Examples include winding numbers
and Chern–Simons levels. A value may follow conditionally on boundary
conditions or an observational input.

**Step 4 — Compute.** Run symbolic identities, deterministic formulae,
Boltzmann approximations, or tests.

**Step 5 — Compare.** Distinguish agreement with an external measurement
from calibration to that measurement.

**Step 6 — Test the rest.** Identify the decisive observable, uncertainty,
timeline, and falsification route.

---

<a id="2-cosmology-calculations-and-measured-data"></a>
## 2. Cosmology: calculations and measured data

### 2.1 Scalar spectral index

Planck 2018 gives a measured scalar spectral index central value
\[
n_s = 0.9649 \pm 0.0042.
\]
The repository’s canonical module reports
\[
n_s^{UM}=0.9635.
\]

The difference is about \(0.33\sigma\) relative to the Planck uncertainty.
This is a real comparison against external data, but it is not independent
confirmation of the full UM derivation.

The calculation is conditionally identified with the winding sector and
radion/Jacobian chain. `docs/CLAIM_MASTER_BOARD.md` records it as derived,
while `FALLIBILITY.md` records the more important qualification: selecting
`n_w=5` within a constrained candidate set uses Planck information as the
final observational selection. The repository has not claimed a
Planck-independent uniqueness result from the action alone.

Sources:

- [`src/core/cmb_amplitude.py`](../../../../src/core/cmb_amplitude.py), `PLANCK_NS`,
  `UM_NS`, and `cobe_normalization_check()`
- [`docs/CLAIM_MASTER_BOARD.md#lane-a--standard-model-parameters-p1p33`](../../../../docs/CLAIM_MASTER_BOARD.md)
- [`FALLIBILITY.md#the-honest-admissions-updated-april-2026`](../../../../FALLIBILITY.md)

### 2.2 Tensor-to-scalar ratio

The canonical braided prediction is
\[
r_{\rm braided}\approx0.0315.
\]
It is compared with the BICEP/Keck 95% upper limit \(r<0.036\). The repository
therefore labels this as consistent with the limit, not as detection of a
primordial tensor mode.

CMB-S4 is documented as a possible future route to a precision test. A
prediction is not an observed primordial tensor signal merely because it is
below a current upper limit.

### 2.3 Scalar amplitude

The scalar amplitude \(A_s\) is the clearest calibration-versus-prediction
lesson in the repository.

The slow-roll routine contains an amplitude formula proportional to the
single coupling \(\lambda\). The function
`cobe_normalization_check()` selects \(\lambda_{\rm COBE}\) so that
\[
A_s(\lambda_{\rm COBE})=A_s^{Planck}.
\]
That is a calibration identity. It is not a first-principles prediction of
\(A_s\).

`src/core/cmb_amplitude.py` and `docs/CLAIM_MASTER_BOARD.md` instead identify
the unresolved physical question as transfer normalization and acoustic peak
amplitude. `FALLIBILITY.md` calls the residual an irreducible CMB amplitude
gap: approximately a factor of 4–7 in acoustic-peak power relative to the
Planck best-fit \(\Lambda\)CDM spectrum.

The repository now routes this result as
`CMB_AMP_CONFIRMED_IRREDUCIBLE`, not as a closed mechanism. In particular:

- Planck supplies the measured pivot amplitude.
- A \(\lambda\) calibration reproduces that pivot.
- It does not independently determine the full acoustic transfer deficit.
- KK tower, brane-backreaction, rolling-radion, and WZ checks are recorded as
  partial or terminal EFT audits, not as a nonperturbative amplitude
  derivation.

### 2.4 Acoustic peak positions

Peak multipoles are often easier to discuss than peak amplitudes because
position is governed mainly by baryonic sound-horizon and angular-distance
geometry. `src/core/cmb_um_planck_crosscheck.py` compares analytic peak
positions with Planck 2018 references using an ISW phase-shift approximation.
The module explicitly states that full Boltzmann integration with CAMB or CLASS
is required for sub-percent precision.

This should be read as a consistency cross-check:

- Standard cosmological inputs are used.
- UM inflationary seeds may be supplied.
- The KK correction is small in the reported approximation.
- Agreement does not create an independent data-derived normalization.

The canonical truth layer therefore separates peak position agreement from
peak amplitude closure. “Positions check” is not “the full CMB spectrum is
derived.”

### 2.5 CMB amplitude, peaks, and standard cosmology

The measured CMB itself is not invented by the UM. The Planck numbers and
Boltzmann or transfer physics remain external inputs unless a separate action
derivation supplies them.

That separation has three practical consequences:

1. A routine using measured Planck constants is a validation exercise.
2. A routine reproducing \(\Lambda\)CDM with UM seed parameters is a
   compatibility exercise.
3. Only an independent derivation of normalization and transfer physics would
   turn those exercises into a first-principles CMB prediction.

---

<a id="3-cosmic-birefringence-and-litebird"></a>
## 3. Cosmic birefringence and LiteBIRD

The repository associates a Chern–Simons term with parity-violating rotation
of CMB polarization. The two-preregistered canonical sectors are:

| Sector | \(k_{\rm CS}\) | Canonical β |
|---|---:|---:|
| (5,7) primary | 74 | approximately \(0.331^\circ\) |
| (5,6) shadow | 61 | approximately \(0.273^\circ\) |

The preregistered admissible window is
\[
[0.22^\circ,0.38^\circ],
\]
and the inter-sector gap
\[
[0.29^\circ,0.31^\circ]
\]
is forbidden for a clean canonical-sector prediction.

### 3.1 What is conditional

The (5,7) and (5,6) values are conditional on the selected braid and
Chern–Simons normalization. The repository also records a separate GW-radion
variant route yielding approximately \(0.351^\circ\) for (5,7) and
\(0.290^\circ\) for (5,6). That variant is model-dependent and does not replace
the canonical preregistration.

The falsification map in
[`3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md`](../../../../3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md)
is therefore the principal repository test, while
[`3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md`](../../../../3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md)
documents the derivation-path ambiguity.

### 3.2 Current evidence

LiteBIRD is a future experiment in the repository’s status documents.
Current repository text lists a launch around 2032 and a target
\(\sigma_\beta\approx0.02^\circ\). Older literature-style hints near
\(\beta\approx0.35^\circ\) are explicitly described as insufficient
precision, not confirmation.

As of this paper’s date, LiteBIRD must not be presented as already measuring
or confirming the UM value. It is an external-wait lane. The controlling
primary rejection rule is unchanged: a LiteBIRD measurement at
\(\geq3\sigma\) outside \([0.22^\circ,0.38^\circ]\) or inside
\([0.29^\circ,0.31^\circ]\) falsifies the braided-winding mechanism. The
secondary radion route is a derivation-path conflict, not an exception or
amendment to that rule.

The current counterclaim or countermeasure is simple:

- A central value consistent with \(0.331^\circ\) would support the (5,7)
  canonical sector.
- A central value near \(0.273^\circ\) would support the (5,6) shadow sector.
- A value outside the admissible window or inside the forbidden gap at the
  preregistered significance would falsify the braided-winding mechanism.
- A value near a model-dependent variant would remain ambiguous and require
  higher-precision follow-up. This ambiguity concerns the separate derivation
  path and measurement precision; it does not suspend or amend the primary
  preregistered falsification rule.

### 3.3 GW birefringence

`src/core/gw_birefringence.py` contains a distinct future GW-angle
calculation and LISA/Einstein Telescope forecasts. This is a separate
observable and not evidence for the CMB-angle prediction.

The repository separately calculates a stochastic KK GW background in
`src/core/kk_gw_background.py`. For a Planck-scale KK scale, it reports
frequencies far above current observatory bands and does not interpret
NANOGrav as an UM KK-GW detection.

---

<a id="4-astronomy-modules-empirical-rescaling-versus-derivation"></a>
## 4. Astronomy modules: empirical rescaling versus derivation

The astronomy modules illustrate why “module exists” is not “cosmological
derivation.”

- `src/astronomy/stellar.py` uses a Jeans criterion, stellar mass-temperature
  scaling, and luminosity, but identifies UM fixed-point interpretations
  alongside established classical equations.
- `src/astronomy/planetary.py` gives Hill-sphere, escape-velocity, orbital
  resonance, accretion, and Titius–Bode helper calculations. The claimed
  winding link for orbital shells is interpretive unless separately derived
  from an action and matched to data.

These are adjacent calculation tools and conceptual models. They do not turn
the 5D ansatz into a validated stellar or planetary formation theory.

---

<a id="5-quantum-foundations-analogy-simulation-and-derivation"></a>
## 5. Quantum foundations: analogy, simulation, and derivation

### 5.1 What `QUANTUM_THEOREMS.md` claims

`1-THEORY/QUANTUM_THEOREMS.md` has sections claiming black-hole information
preservation, a canonical commutation relation, Hawking temperature,
ER=EPR, and several later implications. These statements do not carry
uniform proof status.

The later audit artifacts are decisive:

- `src/core/pillar453_quantum_theorem_audit.py`
- `src/core/pillar456_quantum_theorem_formal_status.py`
- `tests/test_pillar453_quantum_theorem_audit.py`
- `tests/test_pillar456_quantum_theorem_formal_status.py`

### 5.2 The current four-result audit

| Subject | Status after audit | Why |
|---|---|---|
| Black-hole information/unitarity | **Derived conditionally** | FTUM contraction is used beyond its established H¹ or perturbative scope as an assumption |
| Canonical commutation relation | **Conjectural** | The curved-orbifold Moyal/star product is not computed; flat-space deformation is not verified |
| Hawking temperature | **Derived** | A repository-audited KMS/surface-gravity argument is maintained, subject to its stated assumptions |
| ER=EPR | **Conjectural** | Ryu–Takayanagi-style entropy in a KK-deformed bulk is assumed, not derived |

This matters. The original theorem document’s title and summary language
must not be detached from these qualifications. “Resolved,” “derived,” or
“theorem” in an older narrative is not a substitute for the audit’s
epistemic label.

<a id="canonical-commutation-and-quantum-simulation"></a>
### 5.3 Canonical commutation and quantum simulation

The CCR example demonstrates a boundary between classical calculation and
quantum derivation.

`tests/test_quantum_unification.py` checks finite differences, positive
kinetic terms, a nonzero symplectic norm, and finite information quantities.
Those tests validate numerical representations and local identities.

They do **not** demonstrate that canonical quantization follows from a
complete 5D-to-4D action, that the relevant field algebra is a Hilbert-space
operator algebra, or that a curved KK star product gives the physical CCR.
Pillar 456 keeps the CCR in the conjectural register with a named obstruction
and proof criteria.

### 5.4 Hawking temperature

The Hawking-temperature formula may be checked by a helper and tested
numerically, but the numerical helper is not a horizon evaporation derivation.
The repository audit maintains a derived label only for the KMS/surface
gravity argument under the KK background assumptions. It does not establish
full evaporation unitarity or a complete quantum gravity treatment.

<a id="er-epr-and-entanglement"></a>
### 5.5 ER=EPR and entanglement

Topological coupling and entanglement can be compared in a test object, but
an identification of two models is not an experimentally verified geometry–
entanglement theorem. Pillar 453 treats ER=EPR in the KK setting as
conjectural; Pillar 456 requires an RT-formula derivation in the 5D KK
holographic bulk.

### 5.6 The second-quantization paragraph

The closing quantum implication in `QUANTUM_THEOREMS.md` proposes that
second-quantizing \(\phi\) could close the CMB amplitude gap. This is a
programme, not a completed derivation. It does not follow by renaming the
classical radion an operator.

The open obligation requires, at minimum:

1. a justified 5D or effective 4D quantum field action,
2. renormalized one-loop or nonperturbative amplitudes,
3. a derivation of the normalization and transfer relation,
4. agreement with independent CMB observations,
5. a treatment of backreaction and UV completion.

---

<a id="claim-status-evidence"></a>
## 6. Claim/status/evidence table

| Claim or object | Best current status | Evidence or counterevidence boundary |
|---|---|---|
| 5D Kaluza–Klein metric ansatz | Executable ansatz; Tier-1 scope | Algebra and constrained numerical checks exist; full action-to-observable equivalence is open |
| \(n_w=5\) within candidate set | Constrained/algebraic under stated assumptions | Planck/APS or boundary conditions are used; Planck-independent uniqueness remains open |
| \(n_s=0.9635\) | Geometric prediction consistent with Planck | Planck 2018 is \(0.9649\pm0.0042\); 0.33σ comparison, not full closure |
| \(r_{\rm braided}=0.0315\) | Consistent with BICEP/Keck upper limit | Not detection; future CMB-S4/LiteBIRD-related tests may constrain it |
| \(A_s=2.101\times10^{-9}\) | External-data calibration | \(\lambda_{\rm COBE}\) is fit to Planck; not first-principles normalization |
| CMB acoustic peak amplitude deficit | Confirmed irreducible in the repository accounting | Approx. ×4–7 suppression remains open; no nonperturbative transfer closure |
| CMB peak positions | Analytic/adjacent consistency | Standard cosmology and analytic approximations; full Boltzmann precision remains open |
| Cosmic birefringence β | Conditional future prediction | Canonical 0.273°/0.331° preregistration; LiteBIRD pending; variant derivations add ambiguity |
| Planck-scale KK GW background | Calculated frequency/background | Far above observatory bands in the canonical scale; no NANOGrav identification |
| BH information/unitarity | Derived conditionally | H¹/nonperturbative FTUM basin assumption remains |
| Canonical commutation relation | Conjectural | Curved KK star product/Moyal map not verified |
| Hawking temperature | Derived under assumptions | Repository audit maintains derived status; full evaporation remains open |
| ER=EPR | Conjectural | RT formula in KK-deformed holographic bulk not derived |
| Stellar/planetary UM interpretations | Adjacent conceptual/calculational | Classical and phenomenological pieces coexist; not full derived formation theories |

---

<a id="7-falsifiers-and-open-obligations"></a>
## 7. Falsifiers and open obligations

### 7.1 Canonical LiteBIRD falsifier

The repository’s primary cosmic-birefringence rule is:

- \(\beta\in[0.22^\circ,0.38^\circ]\) and outside the \(0.29^\circ\)–
  \(0.31^\circ\) gap can be sector-consistent.
- \(\beta<0.22^\circ\) or \(\beta>0.38^\circ\) at \(\ge3\sigma\) falsifies the
  braided-winding mechanism.
- \(\beta\in[0.29^\circ,0.31^\circ]\) at \(\ge3\sigma\) falsifies the
  braided-winding mechanism under the preregistered rule: neither canonical
  sector is viable in that gap.
- Central agreement with \(0.273^\circ\) or \(0.331^\circ\) can select a
  canonical sector under a sufficiently precise measurement.

This is the primary, pre-registered future falsifier, not current evidence.
The separate \(0.290^\circ\) GW-radion variant is a derivation-path conflict;
it is not an exception to, or amendment of, the registered rule.

### 7.2 CMB and GW falsifiers

`docs/TRUTH_LAYER.md#section-5--secondary-falsifiers-active` documents:

- CMB-S4 \(r<0.010\) at >3σ as a tension/falsification route.
- CMB-S4 \(n_s\) outside the stated window at sufficiently high precision.
- LISA \(\Omega_{\rm GW}\) and wrong spectral shape in the associated sector.
- DESI-era dark-energy routes where the repository predicts \(w_a=0\).

These routes do not all share the same strength or derivation status. They
must be checked against their own preregistration and data, not aggregated
into a general “UM confirmed” headline.

### 7.3 Core open obligations

The checked-out truth layer explicitly retains:

- photon origin and odd-field obstruction;
- independent CMB normalization and transfer corrections;
- action-to-evolution equivalence and physical-time closure;
- relaxation law derivation;
- full inhomogeneous/gauge/orbifold evolution;
- \(\alpha_{\rm GUT}\) and UV kinetic-coefficient predictivity;
- CMB amplitude mechanism and global UV completion;
- nonperturbative quantum-gravity closure;
- curved KK quantization, CCR derivation, and ER=EPR in holographic bulk.

The latest restricted radion–gauge result is linearized, fixed-background
evidence only. It does not earn general nonlinear or full action-to-evolution
closure. The truth-layer reassessment must remain controlling.

---

<a id="8-reproducibility-pointers"></a>
## 8. Reproducibility pointers

This paper does not claim that the commands below were run by the writer.
They are the repository’s stated verification entry points.

### Tier-1 mathematical checks

```bash
python proof/VERIFY.py
python proof/ALGEBRA_PROOF.py
python -m pytest tests/test_metric.py tests/test_evolution.py tests/test_fixed_point.py -q
```

The scope is defined by [`proof/TIER_1_FORMAL.md`](../../../../proof/TIER_1_FORMAL.md).
Passing these checks does not prove every manuscript or pillar claim.

### Cosmology and astronomy-adjacent checks

```bash
python -m pytest tests/test_cmb_um_planck_crosscheck.py -q
python -m pytest tests/test_cmb_amplitude.py tests/test_cmb_acoustic_peak_audit.py -q
python -m pytest tests/test_gw_birefringence.py tests/test_kk_gw_background.py -q
```

The repository also contains dedicated astronomy tests. These should be
interpreted according to the module being exercised rather than as a whole
cosmological proof.

### Quantum audit checks

```bash
python -m pytest tests/test_quantum_unification.py -q
python -m pytest tests/test_pillar453_quantum_theorem_audit.py tests/test_pillar456_quantum_theorem_formal_status.py -q
```

No execution result is inferred merely from a command. The repository’s
canonical status surfaces should be checked for fresh receipts. This paper
does not add or replace a test result.

---

## 9. Plain-language roadmap

If a claim is cosmological, ask:

1. Is the input number measured or assumed?
2. Is the formula derived, calibrated, or fitted?
3. Which part uses standard cosmology?
4. Which future observation would distinguish the sectors?
5. What exact result falsifies the claim?

If a claim is quantum, ask:

1. Is this a classical PDE, a symbolic field identity, or an operator algebra?
2. Are commutators and Hilbert-space structure derived or assumed?
3. Does a test validate code or quantum-field completeness?
4. Are entropy, temperature, entanglement, and unitary evolution each separate?
5. What assumption survives the audit?

The answers are often “both,” “conditional,” or “not yet,” and that honesty
is a feature of the repository’s evidence discipline.

---

<a id="glossary"></a>
## Glossary

**Adjacency track:** A non-hardgate module or comparison that illustrates or
pressures a framework idea without earning hardgate physics status.

**Algebraic/derived:** A result follows from stated assumptions or identities;
the status is not stronger than those assumptions.

**CMB:** Cosmic Microwave Background, the relic radiation field used to
measure primordial perturbations and cosmological parameters.

**CCR:** Canonical commutation relation; in quantum field theory,
\([q,p]=i\hbar\) is the operator form of a symplectic relation.

**Chern–Simons level:** A topological integer coupling that appears in
parity-violating terms in this repository.

**Conjectural:** A proposition with a named hypothesis and obstruction but
without a complete accepted derivation.

**ER=EPR:** A conjectural relation linking quantum entanglement to spacetime
wormhole geometry.

**Falsifier:** A preregistered observation or experiment whose result would
rule out a specified mechanism at a stated significance.

**KK / Kaluza–Klein:** Theory construction that derives lower-dimensional
fields from geometry with compact extra dimensions.

**LiteBIRD:** A future CMB polarization mission documented in the repository
as a birefringence test around 2032.

**Radion:** The scalar field associated with the size or shape of the compact
extra dimension.

**Tier-1 formal surface:** The isolated 5D metric, algebra, evolution and
constraint checks intentionally defined by `proof/TIER_1_FORMAL.md`.

---

<a id="appendix-a-exact-source-register"></a>
## Appendix A — Exact source register

| Source | Entry or anchor | Use in this paper |
|---|---|---|
| `proof/TIER_1_FORMAL.md` | Formal scope; verification commands; epistemic labels | Tier-1 boundary |
| `docs/TRUTH_LAYER.md` | Foundation reassessment | Metric correction, photon obstruction, UV/action gaps |
| `docs/TRUTH_LAYER.md` | `#section-4--primary-falsifier-litebird-birefringence-2032` | LiteBIRD map |
| `docs/TRUTH_LAYER.md` | `#section-5--secondary-falsifiers-active` | CMB-S4, DESI, GW, collider routes |
| `docs/CLAIM_MASTER_BOARD.md` | Lane A \(n_s/r\), CMB and baseline claim rows | Claim registry |
| `docs/CLAIM_LABEL_STANDARD.md` | Epistemic labels | Derived/constrained/conjectural vocabulary |
| `FALLIBILITY.md` | CMB amplitude and admissions | Open problems and admissions |
| `1-THEORY/QUANTUM_THEOREMS.md` | Parts XII–XV, looking-ahead sections | Quantum claims and later implications |
| `src/core/pillar453_quantum_theorem_audit.py` | `THEOREM_AUDIT` | BH, CCR, Hawking, ER=EPR audit |
| `src/core/pillar456_quantum_theorem_formal_status.py` | CCR/ER=EPR conjectures | Obstructions and proof criteria |
| `src/core/cmb_amplitude.py` | `cobe_normalization_check()` | Calibration boundary |
| `src/core/cmb_um_planck_crosscheck.py` | `um_vs_planck_peak_comparison()` | Analytic peak cross-check |
| `src/core/gw_birefringence.py` | GW beta API | Separate GW observable |
| `src/core/kk_gw_background.py` | KK GW summary | Frequency/background boundary |
| `src/astronomy/stellar.py` | Stellar fixed-point and Jeans helpers | Adjacent astronomy |
| `src/astronomy/planetary.py` | Orbital and resonance helpers | Adjacent astronomy |
| `tests/test_quantum_unification.py` | Theorem XII–XV test classes | Finite numerical checks |
| `tests/test_cmb_um_planck_crosscheck.py` | CMB cross-check tests | Analytic consistency scope |
| `3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md` | β sectors, window, and gap | Canonical preregistration |
| `3-FALSIFICATION/BIREFRINGENCE_CLARIFICATION.md` | Canonical versus GW-radion path | Model-dependent counterbranch |

## External sources register

The following external sources are independent reference material. They are
listed separately from the repository register above. They are **not**
endorsements of AxiomZero or UM and generally do not test UM-specific claims.
For each entry, the role and the boundary of what it establishes are stated.

1. **Planck Collaboration (2020), “Planck 2018 results. VI. Cosmological
   parameters,” *Astronomy & Astrophysics* 641, A6.**
   DOI: https://doi.org/10.1051/0004-6361/201833910
   **Role:** external-data benchmark for \(n_s\), \(A_s\), acoustic scales,
   and \(\Lambda\)CDM cosmological parameters.
   **Does not establish:** UM winding selection, the UM CMB normalization
   mechanism, or any UM-specific birefringence prediction.

2. **BICEP2/Keck Collaboration (2021), “Improved Constraints on Primordial
   Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through
   the 2018 Observing Season,” *Physical Review Letters* 127, 151301.**
   DOI: https://doi.org/10.1103/PhysRevLett.127.151301
   **Role:** authoritative external tensor-to-scalar upper bound
   \(r_{0.05}<0.036\) at 95% confidence.
   **Does not establish:** detection of UM’s predicted \(r=0.0315\), a UM
   derivation of tensor production, or preference for UM over competing models.

3. **LiteBIRD Collaboration (2023), “Probing Cosmic Inflation with the
   LiteBIRD Cosmic Microwave Background Polarization Survey,” *Progress of
   Theoretical and Experimental Physics* 2023, 042F01.**
   DOI: https://doi.org/10.1093/ptep/ptac150
   **Role:** official mission and forecast method for future CMB polarization
   and primordial-tensor constraints.
   **Does not establish:** a measured UM birefringence value or the UM claim
   that LiteBIRD will identify a specific UM sector; no UM result is part of
   the mission-survey report.

4. **Minami, Y. and Komatsu, E. (2020), “New Extraction of the Cosmic
   Birefringence from the Planck 2018 Polarization Data,” *Physical Review
   Letters* 125, 221301.**
   DOI: https://doi.org/10.1103/PhysRevLett.125.221301
   **Role:** primary-data background for a possible \(\beta\approx0.35^\circ\)
   hint and for polarization-angle systematic mitigation.
   **Does not establish:** the UM (5,7) prediction, confirmation of UM sector
   selection, or a detection at the precision needed for UM falsification.

5. **Diego-Palazuelos, P. et al. (2022), “Cosmic Birefringence from the
   Planck Data Release 4,” *Physical Review Letters* 128, 091302.**
   DOI: https://doi.org/10.1103/PhysRevLett.128.091302
   **Role:** independent external-data counterclaim/background for foreground-
   and sky-mask-dependent birefringence estimates.
   **Does not establish:** LiteBIRD confirmation, UM sector selection, or an
   UM-specific relation between \(k_{\rm CS}\) and \(\beta\).

6. **Lewis, A., Challinor, A., and Lasenby, A. (2000), CAMB
   cosmological Boltzmann-code paper, “Efficient computation of CMB anisotropies
   in closed Friedmann-Robertson-Walker models,” *Astrophysical Journal* 538,
   473.**
   DOI: https://doi.org/10.1086/309179
   **Role:** established Boltzmann/CMB method benchmark.
   **Does not establish:** UM peak amplitudes, UM transfer normalization, or
   UM action-derived modifications to the CMB.

7. **DESI Collaboration (2024), “DESI 2024 VI: Cosmological Constraints from
   the Measurements of Baryon Acoustic Oscillations.”**
   Stable record: https://arxiv.org/abs/2404.03002
   **Role:** external BAO benchmark for distance scales and dark-energy
   model comparisons.
   **Does not establish:** a UM dark-energy prediction, frozen-radion
   status, or a UM-specific fit to DESI data.

8. **NANOGrav Collaboration (2023), “The NANOGrav 15 yr Data Set: Evidence
   for a Gravitational-wave Background,” *Astrophysical Journal Letters* 951,
   L8.**
   DOI: https://doi.org/10.3847/2041-8213/acdac6
   **Role:** external evidence for a correlated nanohertz gravitational-wave
   background.
   **Does not establish:** that the source is UM KK compactification; it does
   not independently test or validate the UM GW spectrum.

9. **Hawking, S. W. (1975), “Particle Creation by Black Holes,”
   *Communications in Mathematical Physics* 43, 199–220.**
   DOI: https://doi.org/10.1007/BF02345020
   **Role:** primary semiclassical background for Hawking radiation and
   horizon temperature.
   **Does not establish:** UM information preservation, a UM horizon formula,
   or complete evaporation unitarity in UM.

10. **Ryu, S. and Takayanagi, T. (2006), “Aspects of Holographic Entanglement
    Entropy,” *Journal of High Energy Physics* 2006(08), 045.**
    DOI: https://doi.org/10.1088/1126-6708/2006/08/045
    **Role:** peer-reviewed method/background for holographic entanglement
    entropy in AdS/CFT settings.
    **Does not establish:** Ryu–Takayanagi formula validity in the UM
    KK-deformed bulk or the UM ER=EPR conjecture.

11. **Maldacena, J. and Susskind, L. (2013), “Cool Horizons for Entangled
    Black Holes,” arXiv:1306.0533.**
    Stable record: https://arxiv.org/abs/1306.0533
    **Role:** background/conceptual proposal for ER=EPR.
    **Does not establish:** UM entanglement-to-geometry identification or
    that UM reproduces ER=EPR; UM’s KK-specific version remains conjectural.

## Appendix B — Evidence classes

**External measured data:** Planck and BICEP/Keck central values or limits
supplied to a comparison or calibration.

**Repository calculation:** A deterministic formula or simulation in a source
module whose output follows from declared inputs.

**Symbolic derivation:** An identity or theorem whose assumptions are
inspectable and whose algebra or formal certificate is available.

**Conditional theorem:** A result requiring an axiom, boundary condition,
candidate set, or UV action that is not independently established.

**Conjecture:** A proposed relation with a named obstruction and proof criteria.

**Future test:** A preregistered observation not yet used as evidence.

**Adjacent track:** A conceptual or engineering calculation that does not
change hardgate physics labels.

---

## Index

- [A_s / scalar amplitude](#2-cosmology-calculations-and-measured-data)
- [Astronomy modules](#4-astronomy-modules-empirical-rescaling-versus-derivation)
- [BICEP/Keck and tensor ratio](#claim-status-evidence)
- [Birefringence and LiteBIRD](#3-cosmic-birefringence-and-litebird)
- [Black-hole information and Hawking temperature](#5-quantum-foundations-analogy-simulation-and-derivation)
- [CMB amplitude and peak positions](#2-cosmology-calculations-and-measured-data)
- [Canonical commutation relation](#canonical-commutation-and-quantum-simulation)
- [ER=EPR](#er-epr-and-entanglement)
- [Falsifiers](#7-falsifiers-and-open-obligations)
- [Tier-1 formal surface](#1-a-five-minute-model)

## Further reading

- `proof/README.md` — scope of the isolated formal core.
- `docs/TRUTH_LAYER.md#foundation-reassessment` — current foundation
  counterexamples and corrections.
- `FALLIBILITY.md` — admissions, unresolved problems, and falsifiers.
- `docs/CLAIM_MASTER_BOARD.md` — claim-by-claim registry.
- `1-THEORY/UNIFICATION_PROOF.md` — broader repository projection arguments,
  with the current reassessment controlling.
- `1-THEORY/QUANTUM_THEOREMS.md` — quantum narratives and implications, read
  together with the 453/456 audit results.
- `src/core/cmb_acoustic_peak_audit.py`,
  `src/core/cmb_acoustic_amplitude_rg.py`, and
  `src/core/cmb_um_planck_crosscheck.py` — CMB calculations.
- `src/core/gw_architecture_limit.py` and
  `src/core/kk_gw_background.py` — GW calculations.
- `3-FALSIFICATION/PREREGISTRATION/LITEBIRD_BETA_PREREGISTRATION.md` —
  LiteBIRD preregistration.

---

## Editorial Gate 1 — Cosmology evidence gate

**Certified:** Cosmological calculation, external measurement, and future
observation are separated. The CMB amplitude calibration is not described as
a first-principles prediction. LiteBIRD is future evidence, and no current
confirmation is claimed.

## Editorial Gate 2 — Quantum derivation gate

**Certified:** Quantum theorem titles are qualified against gap analysis and
the Pillar 453/456 audit. Quantum tests are described as numerical or
symbolic evidence, not a complete quantum-gravity derivation.

## Editorial Gate 3 — Provenance and scope gate

**Certified:** This paper is newly synthesized for this commissioned entry,
not identified as a Substack rewrite. It is grounded in the checked-out
mainline; remote branch refs were not comprehensively ingested or reconciled,
and unmerged work is not canonical.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
