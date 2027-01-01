---
paper_id: 03-human-biology-and-consciousness-01
category: human-biology-and-consciousness
type: original-commissioned-whitepaper
version: 1
title: "Human Biology and Consciousness: Repository Models and Epistemic Boundaries"
date: 2027-01-01
original_work_provenance: newly synthesized from cited repository sources; not a Substack rewrite
source_revision: fbd745261575f539fa43a387a3096fe41cec90d3
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
source_scope:
  repository_revision: "checked-out mainline source commit fbd745261575f539fa43a387a3096fe41cec90d3"
  repository_branch_names: "not used as the sole source pin"
  external_source_register: "separate Appendix D; external sources are not AxiomZero/UM endorsements or validations"
---

# Human Biology and Consciousness:
# Repository Models and Epistemic Boundaries

**PsiCat Whitepaper v1 · Series/Season One**

**Date:** 2027-01-01  
**Edition:** Original commissioned entry whitepaper  
**Commission:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.

*Original-work provenance: this is newly synthesized from cited Unitary Manifold repository sources and is not a Substack rewrite.*

## Table of contents

- [Scope notice](#scope-notice)
- [Epistemic map](#epistemic-map)
- [Biology](#biology)
- [Medicine](#medicine)
- [Neuroscience](#neuroscience)
- [Psychology](#psychology)
- [Genetics](#genetics)
- [Consciousness](#consciousness)
- [Evidence/status](#evidence-status)
- [Boundaries and validation](#boundaries-validation)
- [Glossary](#glossary)
- [Repository source register](#repository-source-register)
- [Further reading](#further-reading)
- [External source register](#external-source-register)
- [Editorial gates](#editorial-gates)

---

<a id="scope-notice"></a>
## Scope notice

This entry paper explains a selected part of the repository's biological and consciousness lanes. It is **scoped, not full coverage** of all biology work. It does not catalog every module, dataset, experimental interpretation, or adjacent application. Its purpose is narrower: to show how the repository separates data, analogy, executable software, speculative physics, and scientific claim.

The discussion is grounded in the checked-out `mainline` sources available in this worktree. GitHub exposes 1,163 remote branch refs, but this paper does not comprehensively ingest or reconcile them; it does not cherry-pick branch work or promote unmerged work to canonical status.

**Source revision:** the repository source scope is pinned to commit `fbd745261575f539fa43a387a3096fe41cec90d3`.


## Why an entry paper needs a map

Imagine a model train placed beside a real railway. The train can demonstrate a useful idea: cars may follow tracks, signals may control motion, and stations may divide a route. It does not become a physical railway merely because it has moving parts. Likewise, a program may calculate a life-like pattern without proving that biology is governed by the same equations.

The repository makes several kinds of contributions:

1. **Empirical inputs** are observations, public datasets, or published measurements used by a bridge or benchmark.
2. **Analogical/system models** define variables and equations that map a biological, medical, psychological, genetic, or social idea onto a φ/Bμ-style modeling language.
3. **Software outputs** are numbers, classifications, summaries, and certificates produced by Python functions.
4. **Physical claims** assert that the represented biology or consciousness is explained by a 5D Kaluza–Klein mechanism.

Only the fourth category is a claim about physical reality. Passing tests usually establish only that software correctly implements a chosen model.

---

<a id="epistemic-map"></a>
# 1 · The repository's epistemic map

The central boundary is stated in [`5-GOVERNANCE/SEPARATION.md`](../../../../5-GOVERNANCE/SEPARATION.md). It describes four tiers:

- **Tier 1:** the physics core.
- **Tier 2:** speculative physical extensions.
- **Tier 3:** analogical applications.
- **Tier 4:** independent governance frameworks.

The biological, medicine, neuroscience, psychology, and genetics packages are **Tier 3 analogical applications**. Their package READMEs repeat the same boundary: tests confirm code correctness, not that 5D geometry governs the domain.

- [`src/biology/README.md`](../../../../src/biology/README.md)
- [`src/medicine/README.md`](../../../../src/medicine/README.md)
- [`src/neuroscience/README.md`](../../../../src/neuroscience/README.md)
- [`src/psychology/README.md`](../../../../src/psychology/README.md)
- [`src/genetics/README.md`](../../../../src/genetics/README.md)

Consciousness is more carefully split. [`src/consciousness/README.md`](../../../../src/consciousness/README.md) places the coupled-attractor work in Tier 2 as a speculative physics extension, while [`src/consciousness/research_boundaries.py`](../../../../src/consciousness/research_boundaries.py) explicitly forbids ontology proof and AI-sentience proof. Pillar 249 is another adjacent track: [`src/core/pillar249_consciousness_state_cartography_engine.py`](../../../../src/core/pillar249_consciousness_state_cartography_engine.py) forbids diagnostic, prognostic, metaphysical, and postmortem-survival claims.

The broader truth surface also warns against registry inflation. [`FALLIBILITY.md`](../../../../FALLIBILITY.md) and [`docs/TRUTH_LAYER.md#foundation-reassessment`](../../../../docs/TRUTH_LAYER.md#foundation-reassessment) retain open foundation obligations and explain that passing tests or a registered pillar count do not establish complete physical closure.

**Stepwise reasoning**

1. A domain concept is selected.
2. A repository variable or φ-style equation is defined.
3. The function returns a calculated value or classification.
4. Tests check the definition and numerical implementation.
5. The result is labeled according to its evidence class.
6. No stronger ontology is imported merely because the result looks organized.

---

<a id="biology"></a>
# 2 · Biology: life, morphogenesis, and exact kernels

## Life and homeostasis

[`src/biology/life.py`](../../../../src/biology/life.py) defines functions such as `negentropy_rate`, `metabolic_power`, `atp_synthesis_rate`, `is_living`, `cellular_phi_field`, and `homeostasis_defect`. These functions give a software interpretation of living systems: internal organization, energy, ATP synthesis, and deviation from a reference state become φ/Bμ-style quantities.

The equations are conditional. For example, `negentropy_rate(phi, phi_env, lam)` is a calculation whose result is positive when the chosen internal φ exceeds the chosen environmental φ. That is a different statement from proving that organisms maintain negative entropy through 5D geometry. [`tests/test_biology.py`](../../../../tests/test_biology.py) checks signs, scaling, boundary behavior, and formula values.

The model's `is_living` and `homeostasis_defect` outputs are therefore **system-model labels**, not biological diagnoses and not evidence that the φ quantities correspond to a measured tissue property.

## Evolution and morphogenesis

[`src/biology/evolution.py`](../../../../src/biology/evolution.py) provides fitness landscape, selection-gradient, drift, mutation, species-distance, extinction, and population-entropy calculations. [`src/biology/morphogenesis.py`](../../../../src/biology/morphogenesis.py) provides reaction–diffusion, Turing-instability, morphogen-gradient, wavelength, segment-count, and positional-information functions.

These are executable abstractions. They can support a “what if this system obeys these terms?” analysis, but they do not derive real embryonic development from the repository's physics core.

## HOX structures

The biology lane makes a useful distinction between exact kernels and broad claims.

[`src/biology/hox_exact_kernels.py`](../../../../src/biology/hox_exact_kernels.py) promotes:

- a four-cluster integer kernel, `HOX_CLUSTERS_EQ_4`;
- an exact order-theoretic HOX co-linearity kernel.

It explicitly withholds:

- `VERTEBRATE_HOX_GROUPS_EQ_10`;
- full transcription-boundary closure.

The module records 13 vertebrate paralog groups as a known observed contrast. It is more honest to interpret the repository's 2×5 mirror-slot construction as structural analogy than as a complete vertebrate mechanism.

The empirical alignment lane is separate. [`src/biology/hox_kk_alignment.py`](../../../../src/biology/hox_kk_alignment.py) includes published-reference values for Drosophila and zebrafish and computes chi-squared-style and tolerance checks. Those values are empirical inputs. The fit asks whether the repository's positional sequence can reproduce a reference pattern; it does not turn code success into biological mechanism proof.

## Centrosomes and hydration

[`src/biology/centrosome_integer_kernels.py`](../../../../src/biology/centrosome_integer_kernels.py) promotes only integer identities: triplet count and 2×n_w protofilament count. It explicitly leaves the mechanism that would assign specific triplets to curvature components in the falsifiable-prediction lane.

[`src/biology/critical_hydration_kernels.py`](../../../../src/biology/critical_hydration_kernels.py) is similarly split. An algebraic threshold, εr,crit = 1/cs², is a derived consequence of the module's assumed relation. The water-volume and mass-ratio calculation is model-dependent: it uses a Maxwell–Garnett medium model and illustrative dielectric constants, not a measured frequency-dependent THz response. This is a software model and a possible falsifiable prediction, not a validated hydration law.

---

<a id="medicine"></a>
# 3 · Medicine: a model of care, not a clinical system

[`src/medicine/diagnosis.py`](../../../../src/medicine/diagnosis.py) defines diagnostic SNR, disease φ deviation, detection thresholds, screening coverage, uncertainty, federated estimates, bias correction, early-detection benefit, and diagnostic-desert indices.

[`src/medicine/treatment.py`](../../../../src/medicine/treatment.py) defines efficacy, dose–response, resistance probability, combination synergy, polypharmacy interference, dosing error, access barriers, precision-medicine gain, trial efficiency, and cure criteria.

[`src/medicine/systemic.py`](../../../../src/medicine/systemic.py) defines system entropy, administrative overhead, preventive ROI, inequity gradients, clinician burnout, coverage, prevention investment, avoidable mortality, and health-equity indices.

These functions use the repository's modeling vocabulary. `disease_phi_deviation(phi_tissue, phi_healthy)` is the straightforward difference between two supplied numbers. The package has not established that those numbers correspond to a real biological entanglement capacity. Likewise, `treatment_efficacy` is a fraction derived from model states; it is not a result from a clinical trial.

`drug_dose_response` is a Hill-type saturation curve. It may be useful as a familiar mathematical template, but its φ-labeled variables do not make the equation a validated pharmacokinetic or pharmacodynamic model.

The relevant tests are in [`tests/test_medicine.py`](../../../../tests/test_medicine.py). They verify formula behavior, clipping, input validation, monotonicity, and edge cases. They cannot establish efficacy in humans, safe dosing, prognosis, causation, or clinical utility.

**Clinical boundary:** no function, result, or test in this lane should be used for diagnosis, dosing, treatment selection, triage, prognosis, or patient care. This is a research model and a software interface, not a clinical decision-support system.

---

<a id="neuroscience"></a>
# 4 · Neuroscience: neural formulas and one real-data bridge

## Analogical neural and cognitive functions

[`src/neuroscience/neurons.py`](../../../../src/neuroscience/neurons.py) defines threshold, spike, refractory, membrane-potential, adaptation, gain, axon-velocity, and a φ-labeled Hodgkin–Huxley-style current surface.

[`src/neuroscience/synaptic.py`](../../../../src/neuroscience/synaptic.py) defines synaptic transmission, neurotransmitter decay, receptor saturation, plasticity, dopamine and serotonin modulation, glutamate SNR, GABA inhibition, and synaptic delay.

[`src/neuroscience/cognition.py`](../../../../src/neuroscience/cognition.py) defines working memory, attention, cognitive load, decision entropy, learning, consolidation, neural coherence, arousal, flexibility, and information integration.

These are closed software equations. [`tests/test_neuroscience.py`](../../../../tests/test_neuroscience.py) tests that they behave as the source definitions specify. It does not validate a neuron model against an independent electrophysiology benchmark.

## MaleCNS empirical connectome bridge

A narrower empirical lane exists in [`src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py`](../../../../src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py) and [`src/neuroscience/empirical_benchmark.py`](../../../../src/neuroscience/empirical_benchmark.py). It preserves a compact benchmark panel for public MaleCNS v1.0 data and reads committed HTML extracts for one neuron type, LPLC2.

The bridge recomputes partner counts, synapse totals, reciprocity, and concentration-style summaries. It is source-summary reproduction, not whole-CNS simulation or experimental replication. Its own limits state that:

- the full page hash is not verified from the extracts;
- same-type partner labels are not individual-neuron autapses;
- ROI totals are not summed;
- activity data and Gardner-style topology reproduction are pending;
- full paper replication is pending;
- no physical validation or complete connectivity simulation is claimed.

Relevant committed inputs are [`data/malecns/benchmark_panel.json`](../../../../data/malecns/benchmark_panel.json) and [`tests/fixtures/malecns/`](../../../../tests/fixtures/malecns/). The source-summary function and safeguards are tested in [`tests/test_neuroscience.py`](../../../../tests/test_neuroscience.py) and the Pillar 1129-related tests.

This is the strongest epistemic example in the entry lane: it contains real external data, but it is explicitly not a proof of UM physics or consciousness. It demonstrates that empirical provenance can coexist with an adjacent-track model.

---

<a id="psychology"></a>
# 5 · Psychology: behavior as a software vocabulary

[`src/psychology/cognition.py`](../../../../src/psychology/cognition.py) models load, perception, attention bandwidth, memory traces, reasoning, problem solving, creativity, metacognition, executive function, and bias.

[`src/psychology/behavior.py`](../../../../src/psychology/behavior.py) models motivation, reward, habits, decisions, risk tolerance, altruism, aggression, emotional regulation, behavioral flexibility, and conformity.

[`src/psychology/social_psychology.py`](../../../../src/psychology/social_psychology.py) models group cohesion, influence, prejudice, conformity pressure, leadership, trust, crowd dynamics, social identity, cooperation, and social entropy.

The functions are not psychometric instruments, psychiatric assessments, or validated interventions. For example, `cognitive_phi_bias` is an arithmetic difference or ratio in a chosen formula. That result may be compared with another artificial model input, but it is not a person's measured cognitive bias. [`tests/test_psychology.py`](../../../../tests/test_psychology.py) validates the software behavior.

---

<a id="genetics"></a>
# 6 · Genetics: archives, expression, evolution, and design

[`src/genetics/genomics.py`](../../../../src/genetics/genomics.py) represents mutation, diversity, allele frequency, genome complexity, repair, recombination, copy number, epigenetics, transposons, and gene density as φ calculations.

[`src/genetics/expression.py`](../../../../src/genetics/expression.py) represents transcription, translation, folding, regulation, RNA stability, splicing, protein interaction, expression noise, chromatin state, and gene dosage.

[`src/genetics/evolution.py`](../../../../src/genetics/evolution.py) represents selection, drift, fitness, speciation, phylogenetic distance, adaptive radiation, bottlenecks, founder effects, horizontal transfer, and divergence rate.

[`src/genetics/synthetic_biology.py`](../../../../src/genetics/synthetic_biology.py) extends the same metaphor to gene circuits, CRISPR edits, metabolic rewiring, AI-guided design, minimal genomes, containment, DNA storage, directed evolution, circuit noise, and bioeconomy output.

These are not wet-lab protocols or safety certifications. In particular, a synthetic-biology function such as `biosafety_containment_phi` does not prove that a kill switch is reliable. No gene-editing, organism-design, or containment decision is clinically or experimentally validated by this code.

[`tests/test_genetics.py`](../../../../tests/test_genetics.py) checks the implementation of the analogical formulas. Validation would require independently measured biological data, experimentally testable hypotheses, and appropriate biosafety review.

---

<a id="consciousness"></a>
# 7 · Consciousness: the most highly constrained lane

## Coupled fixed-point model

[`src/consciousness/coupled_attractor.py`](../../../../src/consciousness/coupled_attractor.py) implements `ManifoldState`, `CoupledSystem`, coupling, convergence diagnostics, information gap, phase offset, resonance, geometric agency, and a coupled fixed-point iteration. The module defines the brain and universe as coupled state objects and exposes a grid-cell 7/5 ratio test based on discrete grid-module spacings.

The model is speculative rather than a verified account of consciousness. It distinguishes:

- **structural modeling:** state bookkeeping and information-gap/agency diagnostics;
- **phenomenological interpretation:** brain–universe coupling narratives;
- **empirical testing:** frequency-lock predictions and bounded safety heuristics;
- **not justified:** proof of consciousness as a 5D fact or proof of AI sentience or moral patienthood.

Those categories come from [`src/consciousness/research_boundaries.py`](../../../../src/consciousness/research_boundaries.py). [`tests/test_consciousness_research_boundaries.py`](../../../../tests/test_consciousness_research_boundaries.py) tests that the boundary labels remain enforced.

The grid-cell check in `grid_cell_falsification_test` uses published reference ratios as optional empirical input. It reports a 7/5 target, observed mean/SEM, z score, chi-squared, and approximate p value. This is a quantitative model test, not a conscious-experience measurement. Approximate p values do not prove a mechanism, and matching a ratio does not establish a first-principles consciousness theory.

## State cartography

Pillar 249, [`src/core/pillar249_consciousness_state_cartography_engine.py`](../../../../src/core/pillar249_consciousness_state_cartography_engine.py), synthesizes neuromodulator, network, sleep, transition, and geometry inputs into six state scenarios: wake, REM, NREM, anesthesia, coma, and near-death transition.

Its separation guard explicitly says it is for comparative simulation only. It is not a diagnostic device, prognostic instrument, metaphysical declaration, or evidence for awareness after irreversible brain death. [`tests/test_pillar249_consciousness_state_cartography_engine.py`](../../../../tests/test_pillar249_consciousness_state_cartography_engine.py) verifies scenario schema, state arithmetic, separation guards, and ranking behavior.

The consciousness bridge may be structurally useful for organizing hypotheses. It must not be presented as a proof of ontological consciousness, subjective experience, postmortem survival, or clinical state.

---
# Verified external source check

The following independent sources provide background or benchmark context. They are listed separately from repository sources and do **not** endorse or independently validate AxiomZero/UM claims.

- **Stensola, Stensola, Solstad, Frøland, Moser, and Moser (2012), “The entorhinal grid map is discretized,” *Nature*** — method/empirical benchmark source for the repository's grid-cell 7/5 discussion. DOI: `10.1038/nature11649`. It establishes that mammalian grid cells can form discrete scale modules; it does not establish the UM (5,7) resonance or any consciousness ontology.
- **Hodgkin and Huxley (1952), “A quantitative description of membrane current and its application to conduction and excitation in nerve,” *The Journal of Physiology*** — method background for voltage-dependent membrane-current modelling. DOI: `10.1113/jphysiol.1952.sp004764`. It establishes the classical Hodgkin–Huxley formulation; it does not validate repository `φ`-renamed equations or demonstrate UM neural mechanisms.
- **Turing (1952), “The chemical basis of morphogenesis,” *Philosophical Transactions of the Royal Society B*** — background source for reaction–diffusion instability and pattern formation. DOI: `10.1098/rstb.1952.0012`. It establishes a mathematical mechanism for pattern formation under stated assumptions; it does not establish that biological morphogenesis is governed by UM φ/Bμ fields.
- **Gardner, Cantor, and Collins (2000), “Construction of a genetic toggle switch in Escherichia coli,” *Nature*** — benchmark for synthetic-bistability and gene-circuit design. DOI: `10.1038/35002131`. It establishes a synthetic bistable network; it does not establish the repository's FTUM attractor interpretation or validate a biosafety containment mechanism.
- **Reiser lab, “Cell Type Explorer for the Drosophila male CNS” and MaleCNS `male-cns:v1.0` public dataset interfaces** — official external data source used by the repository's compact benchmark. Stable project URL: <https://github.com/reiserlab/celltype-explorer-drosophila-male-cns>. This source supports reproduction of displayed neuron-type partner and ROI summaries; it does not establish whole-CNS biology, consciousness, or UM physics.

---

<a id="evidence-status"></a>
# 8 · Evidence/status table

| Lane | Repository evidence | Empirical input, if any | Software output | Current status |
|---|---|---|---|---|
| Biology/life | [`src/biology/life.py`](../../../../src/biology/life.py), [`tests/test_biology.py`](../../../../tests/test_biology.py) | None required; formulas receive chosen φ/Bμ inputs | Negentropy, metabolic power, homeostasis values | Tier 3 analogical; code checks only |
| Morphogenesis | [`src/biology/morphogenesis.py`](../../../../src/biology/morphogenesis.py), biology tests | Optional published or measured patterns | Instability, wavelength, segment and reaction-diffusion outputs | Analogical/system model; no mechanism closure |
| HOX exact kernels | [`src/biology/hox_exact_kernels.py`](../../../../src/biology/hox_exact_kernels.py), hox alignment module | Reference expression boundaries in alignment module | Integer clusters, mirror pairs, order certificates | Exact structural kernels promoted narrowly; vertebrate 10-group claim withheld |
| Hydration | [`critical_hydration_kernels.py`](../../../../src/biology/critical_hydration_kernels.py) | Illustrative dielectric constants, not measured THz data | Threshold fraction and mass ratio | Exact threshold algebra plus model-dependent prediction |
| Medicine | [`src/medicine/`](../../../../src/medicine/) and [`tests/test_medicine.py`](../../../../tests/test_medicine.py) | None; model inputs are supplied values | SNR, efficacy, risk, coverage, equity outputs | Tier 3; not clinical validation |
| Neuroscience formulas | [`src/neuroscience/`](../../../../src/neuroscience/) and [`tests/test_neuroscience.py`](../../../../tests/test_neuroscience.py) | Model parameters, with no universal calibration shown | Spike, synaptic, and cognition calculations | Tier 3; code checks only |
| MaleCNS bridge | [`empirical_benchmark.py`](../../../../src/neuroscience/empirical_benchmark.py), [`pillar1129...`](../../../../src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py) | Public MaleCNS v1.0 source-table extracts | Partner, synapse, reciprocity and ROI summaries | Adjacent empirical source-summary reproduction; no whole-CNS/physics proof |
| Psychology | [`src/psychology/`](../../../../src/psychology/) and [`tests/test_psychology.py`](../../../../tests/test_psychology.py) | None required; hypothetical φ values | Cognitive, behavioral and social indices | Analogical/system model; no psychometric validation |
| Genetics | [`src/genetics/`](../../../../src/genetics/) and [`tests/test_genetics.py`](../../../../tests/test_genetics.py) | No universal external calibration in base modules | Genomic, expression, evolution and synthetic-biology indices | Analogical/system model; synthetic-biology outputs not containment or trial certificates |
| Consciousness | [`src/consciousness/`](../../../../src/consciousness/) and boundary tests | Optional grid-cell/reference data | Fixed-point diagnostics, agency measures, state rankings | Speculative/adjacent; ontology and clinical claims forbidden |

---

<a id="boundaries-validation"></a>
# 9 · Boundaries and what would validate or falsify the work

## Reproducibility boundaries

The repository contains source-level tests and scripts that can be run by a user in a configured environment. This paper does **not** claim that those commands were executed for this writing.

Useful reproducibility pointers are:

- `python -m pytest tests/test_biology.py -q`
- `python -m pytest tests/test_medicine.py -q`
- `python -m pytest tests/test_neuroscience.py -q`
- `python -m pytest tests/test_psychology.py -q`
- `python -m pytest tests/test_genetics.py -q`
- `python -m pytest tests/test_consciousness_research_boundaries.py tests/test_consciousness_deployment.py tests/test_pillar249_consciousness_state_cartography_engine.py -q`
- `python -m src.neuroscience.empirical_benchmark`
- `python -m pytest tests/test_neuroscience_empirical_benchmark.py tests/test_pillar1129_malecns_connectome_empirical_bridge.py -q`

The commands point to source and tests in the checked-out mainline. They are not a historical execution receipt.

## Validation needs

A substantive validation pathway would require all of the following:

1. **External measurements**, not only values supplied as model inputs.
2. **Pre-registered predictions** with independent endpoints and uncertainty.
3. **Independent replication**, including model baselines and competing hypotheses.
4. **Out-of-sample tests** rather than retuning against the same data.
5. **Human- and domain-expert review** for medicine, neuroscience, psychology, and genetics.
6. **Clinical and regulatory processes** before any medical use.
7. **Mechanism evidence** before an analogy is promoted to a physical explanation.

## Falsification examples

- **Consciousness 7/5 ratio:** the ratio claim should be rejected or revised if pre-registered independent grid-cell data consistently separate from 7/5 beyond the declared uncertainty and no valid measurement ambiguity explains the separation.
- **HOX broad group-count claim:** the repository already records this claim as non-promoted because vertebrates have 13 paralog groups; no broader count should be restored without an independent derivation and consistent biological mapping.
- **Hydration threshold:** the model should fail if a measured frequency-dependent response and a specified Maxwell–Garnett boundary system do not approach the stated threshold as the model's assumptions predict.
- **Medicine and psychology:** a candidate would be falsified if declared outcomes fail independent, pre-registered prospective data under accepted clinical or psychometric standards.
- **Consciousness-state cartography:** it should be considered falsified as a cartography layer if pre-registered rankings systematically fail independent EEG-complexity, arousal, or state-support benchmarks.
- **Physics foundation:** the repo's own [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md) and [`FALLIBILITY.md`](../../../../FALLIBILITY.md) identify broader foundation blockers. These remain open and cannot be bypassed by success in a biological analogy.

A failed analogy does not necessarily falsify the entire 5D framework, and a passing software test does not establish the analogy. The two conclusions are evidence-dependent and should remain separate.

---

<a id="glossary"></a>
# Appendix A · Glossary

- **φ (phi):** a scalar or state variable in the repository; in an application module, its meaning is defined by the chosen model rather than automatically measured in a laboratory.
- **Bμ (B-mu):** an irreversibility/gauge-field variable in the physics framework; application modules reuse it as an analogical stress, noise, or coupling term.
- **FTUM fixed point:** a convergence target for a modelled field or state. It is not automatically a biological attractor.
- **Tier 2:** speculative physics extension.
- **Tier 3:** analogical application, not a physics claim.
- **Tier 4:** independent framework.
- **Empirical input:** a measured or published value supplied to a calculation.
- **Phenomenological interpretation:** a narrative or mapping consistent with a model but not derived from mechanistic evidence.
- **Hardgate:** the repository's more stringent physics claim surface.
- **Adjacent track:** work isolated from the hardgate physics claims.
- **Source-summary reproduction:** recomputation from committed, provenance-bearing extracts or data, without claiming an independent experimental replication.
- **Clinical validation:** evidence that a medical tool is accurate and safe for a defined patient population and use; repository tests do not provide this.

<a id="repository-source-register"></a>
# Appendix B · Repository source register

| Exact repository source | Role in this whitepaper |
|---|---|
| [`5-GOVERNANCE/SEPARATION.md`](../../../../5-GOVERNANCE/SEPARATION.md) | Four-tier epistemic separation |
| [`FALLIBILITY.md`](../../../../FALLIBILITY.md) | Open gaps and fail-closed limitations |
| [`docs/TRUTH_LAYER.md#foundation-reassessment`](../../../../docs/TRUTH_LAYER.md#foundation-reassessment) | Audited foundation reassessment |
| [`docs/CLAIM_LABEL_STANDARD.md`](../../../../docs/CLAIM_LABEL_STANDARD.md) | Claim-label taxonomy |
| [`src/biology/README.md`](../../../../src/biology/README.md) | Biology tier and test interpretation |
| [`src/biology/life.py`](../../../../src/biology/life.py) | Life, metabolism, and homeostasis functions |
| [`src/biology/evolution.py`](../../../../src/biology/evolution.py) | Evolutionary and population calculations |
| [`src/biology/morphogenesis.py`](../../../../src/biology/morphogenesis.py) | Pattern formation and morphogenesis calculations |
| [`src/biology/hox_exact_kernels.py`](../../../../src/biology/hox_exact_kernels.py) | Promotion-safe HOX integer/order kernels |
| [`src/biology/hox_kk_alignment.py`](../../../../src/biology/hox_kk_alignment.py) | Empirical HOX comparison inputs and fit surface |
| [`src/biology/centrosome_integer_kernels.py`](../../../../src/biology/centrosome_integer_kernels.py) | Centrosome integer-kernel boundary |
| [`src/biology/critical_hydration_kernels.py`](../../../../src/biology/critical_hydration_kernels.py) | Exact threshold and model-dependent hydration calculation |
| [`src/medicine/README.md`](../../../../src/medicine/README.md) | Medicine tier boundary |
| [`src/medicine/diagnosis.py`](../../../../src/medicine/diagnosis.py) | Diagnostic analogies |
| [`src/medicine/treatment.py`](../../../../src/medicine/treatment.py) | Treatment and dosing analogies |
| [`src/medicine/systemic.py`](../../../../src/medicine/systemic.py) | Healthcare-system analogies |
| [`src/neuroscience/README.md`](../../../../src/neuroscience/README.md) | Neuroscience tier boundary |
| [`src/neuroscience/neurons.py`](../../../../src/neuroscience/neurons.py), [`synaptic.py`](../../../../src/neuroscience/synaptic.py), [`cognition.py`](../../../../src/neuroscience/cognition.py) | Neural and cognition calculations |
| [`src/neuroscience/empirical_benchmark.py`](../../../../src/neuroscience/empirical_benchmark.py) | Reproduced public-source summary |
| [`src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py`](../../../../src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py) | Provenance-bearing MaleCNS empirical bridge |
| [`src/psychology/README.md`](../../../../src/psychology/README.md) | Psychology tier boundary |
| [`src/genetics/README.md`](../../../../src/genetics/README.md) | Genetics tier and synthetic-biology boundaries |
| [`src/consciousness/README.md`](../../../../src/consciousness/README.md) | Speculative-consciousness boundary |
| [`src/consciousness/research_boundaries.py`](../../../../src/consciousness/research_boundaries.py) | Evidence classes and prohibited ontology claims |
| [`src/consciousness/coupled_attractor.py`](../../../../src/consciousness/coupled_attractor.py) | Coupled fixed-point and grid-cell model |
| [`src/core/pillar249_consciousness_state_cartography_engine.py`](../../../../src/core/pillar249_consciousness_state_cartography_engine.py) | Adjacent consciousness-state atlas |
| [`tests/test_biology.py`](../../../../tests/test_biology.py), [`test_medicine.py`](../../../../tests/test_medicine.py), [`test_neuroscience.py`](../../../../tests/test_neuroscience.py), [`test_psychology.py`](../../../../tests/test_psychology.py), [`test_genetics.py`](../../../../tests/test_genetics.py) | Domain implementation tests |
| [`tests/test_consciousness_research_boundaries.py`](../../../../tests/test_consciousness_research_boundaries.py), [`tests/test_consciousness_deployment.py`](../../../../tests/test_consciousness_deployment.py), [`tests/test_pillar249_consciousness_state_cartography_engine.py`](../../../../tests/test_pillar249_consciousness_state_cartography_engine.py) | Consciousness boundary and state-cartography tests |

<a id="further-reading"></a>
# Appendix C · Further reading

For a one-page hierarchy, begin with [`5-GOVERNANCE/SEPARATION.md`](../../../../5-GOVERNANCE/SEPARATION.md). For scientific limits, read [`FALLIBILITY.md`](../../../../FALLIBILITY.md) and [`docs/TRUTH_LAYER.md`](../../../../docs/TRUTH_LAYER.md). For biology boundaries, read [`src/biology/README.md`](../../../../src/biology/README.md) and [`src/biology/hox_exact_kernels.py`](../../../../src/biology/hox_exact_kernels.py). For medicine and neuroscience boundaries, read their respective package READMEs and source test files. For consciousness, read [`src/consciousness/research_boundaries.py`](../../../../src/consciousness/research_boundaries.py) before any coupled-attractor or state-cartography narrative.

<a id="external-source-register"></a>
# Appendix D · External source register

| External source | Verification | Role in this paper | Boundary |
|---|---|---|---|
| Stensola, Stensola, Solstad, Frøland, Moser, and Moser, “The entorhinal grid map is discretized,” *Nature* (2012) | DOI `10.1038/nature11649`, verified publisher metadata | Empirical method/benchmark context for grid-cell modular spacing | Establishes discrete mammalian grid modules, not a UM 7/5 mechanism or consciousness proof |
| Hodgkin and Huxley, “A quantitative description of membrane current and its application to conduction and excitation in nerve,” *Journal of Physiology* (1952) | DOI `10.1113/jphysiol.1952.sp004764`, verified publisher/PubMed metadata | Method background for membrane-current equations | Establishes classical electrophysiology, not repository φ-physics or UM neural derivation |
| Alan Turing, “The chemical basis of morphogenesis,” *Philosophical Transactions of the Royal Society B* (1952) | DOI `10.1098/rstb.1952.0012`, verified publisher metadata | Method/background for reaction–diffusion pattern formation | Establishes reaction–diffusion mathematics, not UM morphogenesis |
| Gardner, Cantor, and Collins, “Construction of a genetic toggle switch in Escherichia coli,” *Nature* (2000) | DOI `10.1038/35002131`, verified PubMed/publisher metadata | Empirical/engineering benchmark for synthetic bistability | Establishes the constructed synthetic switch, not UM FTUM attractor ontology or biosafety validation |
| Reiser lab, “Cell Type Explorer for the Drosophila Male CNS,” MaleCNS v1.0 | Official project URL: <https://github.com/reiserlab/celltype-explorer-drosophila-male-cns> | External-data source for type-page benchmark reproduction | Establishes only the public dataset/interface; not a UM physics or consciousness validation |

External sources are classified independently. Their presence is not an endorsement or validation of AxiomZero/UM claims.

---

## Index

- **Tier 3 / analogical models:** [Epistemic map](#epistemic-map), [Medicine](#medicine), [Psychology](#psychology)
- **Biology / HOX / morphogenesis:** [Biology](#biology), [Glossary](#glossary)
- **Neuroscience / MaleCNS:** [Neuroscience](#neuroscience), [Evidence/status](#evidence-status)
- **Consciousness / grid cells:** [Consciousness](#consciousness), [Boundaries and validation](#boundaries-validation)
- **Empirical and external sources:** [Evidence/status](#evidence-status), [External source register](#external-source-register)
- **Source provenance:** [Repository source register](#repository-source-register), [Further reading](#further-reading)

---

<a id="editorial-gates"></a>
# Three editorial gate certifications

**Gate 1 — Source traceability:** repository paths, functions, modules, tests, and truth boundaries are named directly. Mainline scope is stated; 1,163 remote branch refs are not claimed to have been reconciled and unmerged work is not treated as canonical.

**Gate 2 — Epistemic boundaries:** empirical inputs, analogical equations, software outputs, speculative consciousness work, and physical claims are kept distinct. No clinical, sentience, ontology, or full-foundation status is promoted.

**Gate 3 — Attribution and reader clarity:** commissioned provenance, the “not a Substack rewrite” statement, a middle-school opening, stepwise reasoning, reproducibility pointers, glossary, and source register are included. These are editorial checks, not scientific or clinical certifications.

---

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
