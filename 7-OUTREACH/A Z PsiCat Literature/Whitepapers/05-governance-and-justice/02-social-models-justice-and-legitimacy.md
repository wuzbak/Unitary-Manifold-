---
paper_id: 05-governance-and-justice-02
category: governance-and-justice
type: original-commissioned-whitepaper
version: 1
date: 2027-01-01
source_revision: fbd745261575f539fa43a387a3096fe41cec90d3
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
original_work_provenance: original; not Substack
source_paths:
  - src/governance/README.md
  - src/governance/social_contract.py
  - src/governance/democracy.py
  - src/governance/stability.py
  - src/governance/resonance_audit.py
  - src/justice/README.md
  - src/justice/courts.py
  - src/justice/sentencing.py
  - src/justice/reform.py
  - tests/test_governance.py
  - tests/test_justice.py
  - tests/test_pentad_governance_boundary.py
  - 5-GOVERNANCE/SEPARATION.md
  - 5-GOVERNANCE/Unitary Pentad/README.md
  - 5-GOVERNANCE/Unitary Pentad/IMPLICATIONS.md
  - proof/TIER_1_FORMAL.md
  - STATUS.md
  - docs/TRUTH_LAYER.md
---

# Social Models, Justice, and Legitimacy: What the Scores Actually Compute

*PsiCat Whitepaper v1 · Series/Season One*  
*Written: 2027-01-01*  
*AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.*  
*Original-work provenance: Newly synthesized from the cited AxiomZero repository sources; not a rewrite of a Substack piece.*

> **Use boundary.** The formulas discussed here are exploratory, analogical application models. They are not validated measures of justice, legitimacy, risk, or institutional quality. **Do not use their unvalidated scores to make real decisions about people**—including decisions about charging, bail, sentencing, parole, custody, benefits, employment, healthcare, or rights.

## Table of contents

- [Abstract](#abstract) · [Reader route and scope](#reader-route-and-scope)
- [Three different questions](#1-three-different-questions) · [Equations compute; values choose](#2-equations-compute-values-choose)
- [Illustrative example](#3-a-step-by-step-illustrative-example) · [Claims and evidence](#4-claims-evidence-and-status)
- [Limitations and validation](#5-limitations-and-a-validation-design) · [Reproducibility](#6-reproducibility-pointers)
- [Conclusion](#conclusion) · [Glossary](#glossary) · [Source register](#source-register)
- [Further reading](#further-reading) · [Editorial gates](#editorial-gates-editorial-checks-only) · [Index](#index)

## Abstract

The repository’s governance and justice packages compute outputs from supplied numbers using explicit formulas: differences, ratios, averages, exponential transformations, and clipping rules. That is a statement about software behavior, not proof that the inputs measure the social concepts named in the functions. Nor does a test of arithmetic show that an outcome is fair, lawful, legitimate, or good. This paper traces the distinction from value choice to formula to output, gives a small hypothetical calculation, and outlines what empirical validation would require. The Unitary Pentad is a separately documented governance framework; it is not an empirical validator for the Tier 3 application models.

## Reader route and scope

This paper is for readers who want to understand what a “justice score” in code means before trusting its label. No advanced mathematics is needed: the examples use ordinary percentages, averages, and division. The scope is the checked-out **mainline** at revision `fbd745261575f539fa43a387a3096fe41cec90d3`; the repository reports 1,163 remote refs, which have not been comprehensively ingested or reconciled here. This is not a review of every branch, jurisdiction, or legal doctrine.

## 1. Three different questions

When a function returns `0.65`, three questions must not be collapsed:

1. **What did the code do?** For example, did it average four inputs correctly?
2. **Do the inputs measure the named idea?** Are “fairness” and “accountability” measured in defensible, reliable ways?
3. **What should a society do?** Which values matter, what trade-offs are acceptable, and who has authority to decide?

Unit tests can support the first question. They cannot answer the second or third by themselves. A formula can be implemented exactly and still be a poor measure. A score’s name does not make it an observation of the thing named.

`src/governance/README.md` and `src/justice/README.md` explicitly describe these packages as Tier 3 analogical applications: tests check faithful implementation of definitions, not whether governance or justice is actually governed by 5D geometry. `5-GOVERNANCE/SEPARATION.md` separates these applications from the Tier 4 Unitary Pentad, which is an independent governance framework inspired by the theory’s structure. The Pentad’s own README likewise says its correctness does not depend on the physics being correct. Neither boundary turns application scores into field-tested social measures.

The formal entry point `proof/TIER_1_FORMAL.md` is deliberately restricted to a mathematical physics surface. The current `STATUS.md` and `docs/TRUTH_LAYER.md#foundation-reassessment` document physics-specific scope and open obligations. That truth context is useful for resisting overclaiming; it does not certify the governance or justice formulas.

## 2. Equations compute; values choose

The packages declare variables such as φ (“phi,” a model quantity) and Bμ (“B-mu,” a modeled disturbance or noise term). In these modules, those symbols are part of the application’s modeling vocabulary. Unless a separate empirical study defines and validates a measurement procedure, they are not direct readings of a physical field in a court or government.

Examples of **software operations** include:

- `social_phi_balance`: sum modeled returns and subtract modeled contributions;
- `democratic_legitimacy`: multiply turnout by a margin factor and a press-freedom input;
- `governance_quality_score`: average five caller-supplied component scores;
- `representation_quality`: interpolate between public/private counsel inputs using income;
- `sentencing_disparity_index`: divide the largest group-mean sentence by the smallest, then subtract one;
- `equal_protection_score`: calculate one minus the standard deviation of group outcome rates divided by their mean, then clip to `[0, 1]`;
- `justice_system_phi`: average four nonnegative inputs.

Choices made **before** those operations are normative or methodological: what counts as fairness or legitimacy; whether equality means similar rates, similar errors, or something else; what data and group categories to use; which values to include; how to weight them; and what action, if any, a threshold should trigger. An arithmetic average does not prove that its ingredients are equally important. A group-rate comparison does not, by itself, explain why the rates differ or show that the groups’ cases are comparable.

The same caution applies to `src/governance/resonance_audit.py`: its normalized Shannon entropy summarizes how evenly supplied contribution magnitudes are distributed, while its thresholds are chosen by the module. Entropy is a defined mathematical quantity; calling it “coherence,” “resonance,” or a governance integrity verdict adds an interpretation that the calculation alone cannot establish.

## 3. A step-by-step illustrative example

**Every number below is hypothetical and illustrative. None is observed data, a recommended threshold, or a validated scale.** Imagine a classroom activity about how formulas work—not an actual court, defendant, or policy review.

1. **Choose illustrative inputs.** Suppose a fictional model uses a public-representation value of `0.2`, private-representation value of `1.0`, annual income of `$30,000`, and median income of `$30,000`. These values are invented for this example.
2. **Run the representation interpolation.** `representation_quality` computes  
   `0.2 + (1.0 − 0.2) × 30,000 / (30,000 + 30,000) = 0.6`.  
   The function returns `0.6`. It has not checked whether income predicts actual legal help, whether either counsel value is measured, or whether the interpolation is fair.
3. **Compute a bail-to-income ratio.** Suppose an imaginary bail amount is `$500` and monthly income is `$2,000`. `bail_phi_impact` returns `min(500 / 2,000, 1) = 0.25`. That means one quarter on this chosen ratio; it does not tell us whether bail is lawful, affordable in a real household, or an appropriate decision.
4. **Compare group averages.** Suppose two fictional groups have sentences `[2, 4]` and `[3, 6]` years. Their means are `3` and `4.5`. `sentencing_disparity_index` returns `4.5 / 3 − 1 = 0.5`. This is a relative difference in these invented group means—not proof of discrimination, equal case circumstances, or a causal explanation.
5. **Average four made-up dimensions.** If `justice_system_phi` is given fairness `0.7`, access `0.6`, rehabilitation `0.5`, and accountability `0.8`, it returns `(0.7 + 0.6 + 0.5 + 0.8) / 4 = 0.65`. The function itself only checks that values are nonnegative; it does not establish a validated 0–1 scale or justify equal weighting.
6. **Stop before a verdict.** The results describe what these functions return under these made-up inputs. They do not rank people, establish wrongdoing, tell a judge what to do, or prove that one institution is more just than another.

The chain is: **chosen concept → chosen inputs and assumptions → implemented equation → numerical output → human interpretation**. Only the equation-to-output link is directly covered by ordinary unit tests. The other links require independent measurement, ethical deliberation, and domain evidence.

## 4. Claims, evidence, and status

| Claim | Evidence/status | What remains unestablished |
|---|---|---|
| Governance and justice functions implement stated arithmetic and validation rules. | **Implemented behavior; software checks encoded.** Function definitions in `src/governance/` and `src/justice/`; corresponding test files. | This paper does not claim a fresh test run. Correct arithmetic does not validate a construct. |
| The package READMEs identify the applications as analogical, not proofs about society. | **Repository scope declaration.** `src/governance/README.md`, `src/justice/README.md`, and Tier 3 of `5-GOVERNANCE/SEPARATION.md`. | A scope label is not an empirical study of model performance. |
| The Pentad is independent of the physics claim. | **Documented design boundary.** `5-GOVERNANCE/SEPARATION.md` Tier 4 and `5-GOVERNANCE/Unitary Pentad/README.md`; `tests/test_pentad_governance_boundary.py` encodes boundary checks. | Tests and declarations do not establish safe, effective real-world deployment. |
| Equal treatment has one uniquely correct numerical definition. | **Not established; normative and empirical question.** Fairness literature identifies trade-offs among particular statistical criteria. | No cited theorem selects society’s values or validates these repository metrics. |
| A repository score predicts an individual’s future conduct or is a sound basis for a legal decision. | **Not established; prohibited use in this paper.** No external validation of these formulas is presented. | Requires a separately designed, lawful, independently reviewed study—and still would not itself authorize a coercive decision. |
| Passing tests prove justice or legitimacy. | **Rejected inference.** Package READMEs state that tests verify code definitions only. | Real-world criterion validity, construct validity, causal effects, and normative legitimacy remain open. |

### External literature: narrow roles

Dressel and Farid’s 2018 *Science Advances* study compared COMPAS with human judgments and a simple predictor on a particular U.S. recidivism dataset; it reported limits in accuracy and group error behavior. It is a useful warning that criminal-justice prediction claims need empirical evaluation. It **does not** test this repository’s equations, establish that every risk tool behaves the same way, or resolve what fairness should mean.

Kleinberg, Mullainathan, and Raghavan prove incompatibility results for specified fairness conditions in risk scoring except in constrained cases. Their work helps explain why multiple fairness targets may conflict. It **does not** prescribe a universal fairness metric, evaluate these repository outputs, or imply that a score should decide a person’s case.

NIST’s AI Risk Management Framework (AI RMF 1.0) is an authoritative voluntary framework for identifying, measuring, managing, and monitoring AI risks. Its emphasis on context, evaluation, monitoring, and appeal is relevant to a possible validation and governance process. It **does not** validate these models, certify compliance, or turn a metric into a lawful or ethical decision.

## 5. Limitations and a validation design

The strongest limitation is simple: the names and equations are not validated measurement instruments. In particular:

- **Construct validity:** Terms such as legitimacy, justice quality, representation quality, and rehabilitation need operational definitions and evidence that measurements reflect those concepts.
- **Normative incompleteness:** Equal-protection scores based on outcome-rate dispersion do not represent every theory of fairness. Even mathematically sound criteria can express competing goals.
- **Case mix and causality:** Group-average sentence differences do not control for offense, role, prior record, plea, jurisdiction, or other relevant factors. A raw difference is not a causal account of discrimination; an adjusted result is not automatically causal either.
- **Scale and aggregation:** Inputs can use incompatible units or ranges. A mean can hide extreme harms and distributional differences. Some functions clip outputs, others do not; the caller must inspect the exact contract.
- **Data limits and transfer:** Missing records, selection into the system, changing law, and local practice can distort results. A model framed around the U.S. context cannot be assumed portable to other places.
- **High-stakes consequences:** A score can appear more authoritative than the evidence warrants. No unvalidated score should be used to make real decisions about people, even if a dashboard labels it fairness, risk, legitimacy, or quality.

A responsible **research-only** validation program would proceed in stages:

1. **Pre-specify the claim.** Define the construct, target population, unit of analysis, time period, intended descriptive use, and prohibited uses. Have legal, measurement, statistical, ethics, and affected-community reviewers challenge the definitions.
2. **Audit inputs and measurement.** Document provenance, missingness, reliability, uncertainty, data permissions, group definitions, and whether proxies encode institutional decisions. Establish units and valid ranges before combining components.
3. **Test construct and criterion validity.** Compare measures against multiple independently justified criteria, not one convenient proxy. Evaluate whether results are stable under plausible alternative definitions and weights.
4. **Assess subgroup behavior and harm.** Report sample sizes, uncertainty intervals, error and missing-data patterns, and intersectional groups where privacy and sample size permit. Do not equate parity in one statistic with fairness overall.
5. **Study causality separately.** If the question is whether an intervention improves outcomes, use an ethically and legally reviewed design capable of identifying causal effects, with pre-registered outcomes and safeguards. A formula’s direction or monotonicity is not causal evidence.
6. **Replicate and govern.** Seek independent replication, publish methods and limitations, provide contest and correction mechanisms, monitor drift, and define suspension or withdrawal criteria. External validation would support only the studied use and population—not a blanket authorization for individual decisions.

## 6. Reproducibility pointers

The implementation and test map can be inspected with:

```bash
python -m pytest tests/test_governance.py tests/test_justice.py -q
python -m pytest tests/test_pentad_governance_boundary.py -q
```

These are pointers only: **no test execution is claimed in this paper**. The first command checks selected software behavior in the application modules; the second checks repository-declared Pentad boundary safeguards. Neither is an empirical validation of a social measure. For formula review, start with the function named in each example and follow the import/test descriptions at the top of `tests/test_governance.py` and `tests/test_justice.py`.

## Conclusion

The repository’s formulas compute precisely specified transformations of supplied values. Their outputs are conditional model results—not verdicts, validated facts about justice, or permission to decide what happens to a person. Keep value choices visible, test software separately from social claims, and prohibit individual high-stakes use unless and until a separate, rigorous, lawful validation and governance process has established a narrowly defined basis for it.

## Glossary

- **Analogical application:** A model that applies a mathematical vocabulary to another domain without proving the domain is literally governed by that mathematics.
- **Construct validity:** Evidence that a measurement meaningfully represents the idea it is supposed to measure.
- **φ (phi):** A named model quantity in these modules; not, by its variable name alone, a measured social or physical property.
- **Bμ (B-mu):** A modeled disturbance/noise term used in the framework’s notation.
- **Composite score:** A number made by combining multiple inputs, often with averaging or weighting.
- **Criterion validity:** Evidence that a measurement relates to an independently justified outcome or standard.
- **Normative choice:** A value judgment about what should count as fair, legitimate, or desirable.
- **Unit test:** A check of software behavior for specified inputs; not a test of social truth by default.
- **Validation:** Evidence that a measurement or model is fit for a clearly specified purpose, population, and use.

## Source register

| ID | Source | Role and boundary |
|---|---|---|
| R1 | `src/governance/README.md`; `src/justice/README.md` | Primary scope statements: tests confirm code definitions, not social truth. |
| R2 | `src/governance/social_contract.py`; `democracy.py`; `stability.py`; `resonance_audit.py` | Implemented governance transformations and declared API. |
| R3 | `src/justice/courts.py`; `sentencing.py`; `reform.py` | Implemented court, sentencing, and reform transformations. |
| R4 | `tests/test_governance.py`; `tests/test_justice.py` | Software assertions organized by function; no execution receipt claimed. |
| R5 | `5-GOVERNANCE/SEPARATION.md`; `5-GOVERNANCE/Unitary Pentad/README.md`; `IMPLICATIONS.md`; `tests/test_pentad_governance_boundary.py` | Separates Tier 3 analogical applications from the independent Tier 4 Pentad; tests encode selected boundary declarations. |
| R6 | `proof/TIER_1_FORMAL.md`; `STATUS.md`; `docs/TRUTH_LAYER.md#foundation-reassessment` | Current formal perimeter and truth-status context; these documents do not validate social models. |
| E1 | Dressel, J., & Farid, H. (2018). “The accuracy, fairness, and limits of predicting recidivism.” *Science Advances*, 4(1), eaao5580. [doi:10.1126/sciadv.aao5580](https://doi.org/10.1126/sciadv.aao5580) | Peer-reviewed empirical example of evaluating one recidivism tool and comparison methods on a specific dataset; not evidence about these repository formulas. |
| E2 | Kleinberg, J., Mullainathan, S., & Raghavan, M. (2017). “Inherent Trade-Offs in the Fair Determination of Risk Scores.” *8th Innovations in Theoretical Computer Science Conference*, LIPIcs 67, 43:1–43:23. [doi:10.4230/LIPIcs.ITCS.2017.43](https://doi.org/10.4230/LIPIcs.ITCS.2017.43) | Formal results about incompatibility among specified fairness criteria; not a universal fairness prescription or evaluation of this code. |
| E3 | NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1. [Official publication](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) | Authoritative voluntary risk-management framework; useful process context, not a validation or certification of these models. |

## Further reading

- `7-OUTREACH/A Z PsiCat Literature/Whitepapers/05-governance-and-justice/01-hils-governance-and-justice-models.md` — overview of the Pentad boundary and application-model lane.
- `5-GOVERNANCE/SEPARATION.md` — repository’s four-tier epistemic map.
- NIST AI RMF 1.0 — risk mapping, measurement, management, and monitoring.
- Dressel and Farid (2018) — empirical evaluation limits in one criminal-justice prediction context.
- Kleinberg et al. (2017) — formal trade-offs among specified risk-score fairness properties.

## Editorial gates (editorial checks only)

1. **Uplift quality:** Pass — the paper adds a plain-language path from a model definition to a computed number and explicitly marks where evidence stops.
2. **Factual and epistemic integrity:** Pass — repository behaviors, external literature roles, normative choices, and unvalidated status are separated; no test execution or external peer review is claimed.
3. **Human readability:** Pass — the illustrative arithmetic is stepwise and labeled hypothetical, with technical terms defined in the glossary.

These gates are editorial checks, not scientific, legal, deployment, or external-review certifications.

## Index

- **Application models, analogical scope:** [Three different questions](#1-three-different-questions)
- **Composite scores and normative choices:** [Equations compute; values choose](#2-equations-compute-values-choose)
- **Illustrative arithmetic:** [Step-by-step example](#3-a-step-by-step-illustrative-example)
- **Evidence status and fairness trade-offs:** [Claims, evidence, and status](#4-claims-evidence-and-status)
- **Validation, data, and high-stakes limits:** [Limitations and validation design](#5-limitations-and-a-validation-design)
- **Unit tests and reproducibility:** [Reproducibility pointers](#6-reproducibility-pointers)
- **Pentad boundary:** [Three different questions](#1-three-different-questions) · [Claims, evidence, and status](#4-claims-evidence-and-status)
- **Sources and terminology:** [Source register](#source-register) · [Glossary](#glossary)

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
