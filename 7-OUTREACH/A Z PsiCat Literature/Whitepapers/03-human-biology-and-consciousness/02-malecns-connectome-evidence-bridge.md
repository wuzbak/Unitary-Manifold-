---
paper_id: 03-human-biology-and-consciousness-02
category: human-biology-and-consciousness
type: original-commissioned-whitepaper
version: 1
title: "MaleCNS Connectome Evidence Bridge"
date: 2027-01-01
metadata: "PsiCat Whitepaper v1 · Series/Season One"
commissioned_tag: "AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai."
original_work_provenance: "Newly synthesized for this commission; not a Substack rewrite."
source_revision: "fbd745261575f539fa43a387a3096fe41cec90d3"
review_status: author self-check complete; independent internal editorial review pending
external_peer_review: not yet performed
source_scope:
  repository_revision: "checked-out mainline source commit fbd745261575f539fa43a387a3096fe41cec90d3"
  remote_refs: 1163
  remote_ref_reconciliation: "not comprehensive"
---

# MaleCNS Connectome Evidence Bridge

**PsiCat Whitepaper v1 · Series/Season One**

## Table of contents

- [Executive finding](#executive-finding)
- [Reader route](#reader-route)
- [Evidence chain](#evidence-chain-step-by-step)
- [Evidence table](#evidence-table)
- [Claim boundaries](#four-claims-that-must-not-be-collapsed)
- [Integrity gaps](#integrity-and-validation-gaps)
- [Reproduction route](#reproduction-route-commands-listed-not-executed-for-this-paper)
- [Glossary](#glossary)
- [Source register](#source-register-and-external-references)
- [Further reading](#further-reading)
- [Editorial gate certifications](#editorial-gate-certifications)
- [Index](#index)

## Executive finding

**Commissioned tag:** AxiomZero Technologies & Consulting, SPC commissioned work: Edited and written by PsiCat Ai.  
**Original-work provenance:** Newly synthesized for this commission; not a Substack rewrite.

The MaleCNS bridge has a real, bounded empirical contact point: committed HTML extracts from the Reiser Lab Cell Type Explorer's LPLC2 page can be hash-checked and their displayed partner labels and synapse-count summaries recomputed offline. The repository also carries a seven-type benchmark panel and code that ranks its stored observables. Those are different evidence tiers. The local verification path does **not** refetch or rederive the six other types' page data, and it does not reconstruct the MaleCNS connectome from raw electron-microscopy material.

Accordingly, the strongest supported description is **source-summary reproduction for one neuron-type page**, plus a **stored-summary comparison panel**. Neither is raw-data reanalysis, an independent replication, a full-connectome reconstruction, nor evidence for a physical theory or a theory of consciousness. This is a fly-CNS methods bridge, not direct human-biology evidence.

### Reader route

For code and inputs, follow `src/neuroscience/empirical_benchmark.py` → `src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py` → `tests/fixtures/malecns/` and `data/malecns/benchmark_panel.json` → the two focused test files. For the repository's declared interpretation, read `4-IMPLICATIONS/brain/MALECNS_CONNECTOME_BRIDGE.md`; for the broader epistemic boundary, use `proof/TIER_1_FORMAL.md`, `STATUS.md`, and `docs/TRUTH_LAYER.md#foundation-reassessment`. The latter formal-scope documents do not certify this biology lane.

### Evidence chain, step by step

1. **Public source surface.** The Reiser Lab Cell Type Explorer documents `male-cns:v1.0`, its neuPrint dataset UUID (`4b2087c0fbe046bfaf0d60bc970e3e5d`), and neuron-type pages with upstream, downstream, and ROI tables. The bridge records seven page URLs: LPLC2, LC4, EPG, AN01B004, DNa02, MN5, and 5-HTPLP01.
2. **Committed representation.** `benchmark_panel.json` stores per-type counts, partner summaries, reciprocity, concentration, neurotransmitter summaries, ROI/domain totals, and page URLs/full-page SHA-256 values. The panel is not the raw connectome. For LPLC2, three table-only HTML extracts are committed as fixtures; equivalent table extracts for the other six types are not in this fixture set.
3. **Byte-level checks.** The empirical benchmark checks the three LPLC2 fixture byte strings against their embedded SHA-256 digests before parsing. It also checks the panel's dataset label/UUID, exactly one LPLC2 row, and that row's URL and *recorded* full-page digest. The full-page digest is not verified: the local files contain table extracts, not the hashed full page.
4. **Parsing.** The bridge parser reads partner labels, cell counts, neurotransmitter labels, synapse counts (preferring the `∑ connections` attribute), and percentages from displayed HTML table cells. Its ROI parser reads table values and labels. It accepts some HTML variation and rejects rows with fewer than six cells; it is a purpose-built parser for this page format, not a general HTML or upstream-schema validator.
5. **Recomputed summaries.** The empirical module counts upstream/downstream partner types, sums displayed synapse weights, intersects/unites partner-name sets, sums each direction's five largest weights, and extracts the LPLC2-to-LPLC2 type-level weight. It counts ROI rows but does not sum overlapping ROI totals. A second, simpler regex-based test independently counts source labels and `∑ connections` attributes for the LPLC2 extracts, reducing dependence on the production parser for those particular totals.
6. **Cross-checks and control.** The recomputed LPLC2 summaries are compared with literal expectations and selected panel fields. The downstream label-shuffle control assigns every displayed weight to the LPLC2 label once, preserving the weight multiset and total. It is explicitly descriptive: exchangeable type labels are an assumption, so its 1/692 tail fraction is not a biological p-value.
7. **Stored-panel analysis.** The Pillar 1129 functions rank the panel's *stored* Jaccard reciprocity, concentration, entropy, and bridge metadata. A bridge is defined in code as both stored central-brain and VNC/motor totals being at least 100. Those functions do not query the public pages or recalculate every panel field from source extracts.

### Evidence table

| Evidence item | What is present / checked | Narrow reading |
|---|---|---|
| Dataset identity | Panel manifest names `male-cns:v1.0` and UUID `4b2087c0fbe046bfaf0d60bc970e3e5d`; runtime checks both. | Identity string consistency, not a fresh handshake with neuPrint. |
| LPLC2 source bytes | Upstream, downstream, and ROI table extracts have committed expected SHA-256 values. | Detects changed local bytes relative to constants; does not prove who supplied them or that they equal a particular live page. |
| LPLC2 partner summaries | 536 upstream types / 350,542 displayed input synapses; 692 downstream / 182,982 output; 440 reciprocal types; 788 in the union. | Recomputed from displayed type-level rows only. |
| LPLC2 concentration and self-type entry | Top-five weights: 127,817 input and 86,491 output; LPLC2 row has 46,178 in each direction. | Same-type aggregate is not an individual-neuron autapse. |
| LPLC2 ROI table | Eight rows parsed/countable. | No inference from summed ROI totals; regions can overlap. |
| Label-shuffle sensitivity | 692 assignments, one at least as large as observed; observed output share 46,178/182,982 (about 25.24%). | Descriptive rank under label exchange, not a null model validated for biology or significance test. |
| Seven-type panel | Seven named types and stored derived fields; report surfaces panel rankings and two threshold-crossing bridge labels. | Compact benchmark/metadata surface; most per-type source values are not recomputed by the LPLC2 reproduction routine. |
| Dataset-wide scale | Repository constants/documentation give approximate scale; the upstream paper and catalog have their own versioned counts. | Context only. These headline totals are not measured by this benchmark. |

### Four claims that must not be collapsed

- **Source-summary reproduction:** repeat arithmetic and parsing of already committed public-page table extracts. This is what the LPLC2 routine attempts.
- **Raw-data reanalysis:** independently work from source EM volumes, segmentation/reconstruction, synapse annotations, and documented provenance. No such raw input or end-to-end reconstruction is included here.
- **Independent replication:** an independent team or pipeline obtains and analyzes the evidence without relying on the same extracted tables and stored panel. The repo's regex test is a useful independent *counting path* over the same files, not an independent dataset acquisition or scientific replication.
- **Full connectome reconstruction:** reconstruct the graph at dataset scale from imaging/segmentation and synapse evidence. The benchmark stores a seven-type summary slice; it does not perform this work.

Likewise, connectome description is not **physics or consciousness evidence**. Wiring summaries can motivate bounded neuroscience questions, but these data do not establish subjective experience, a consciousness mechanism, a human-brain result, a 5D geometric ontology, or validation of Unitary Manifold physics. The repository labels Pillar 1129 an adjacent track and sets its theory-of-everything score delta to zero.

### Integrity and validation gaps

- **Upstream immutability:** the recorded URLs use the mutable `main` branch. The current upstream commit, fetch time for the committed extracts, and a content-addressed release bundle are not recorded alongside them.
- **Incomplete page evidence:** the full-page digest exists only as a recorded string; it cannot be checked against table-only extracts. Six other page hashes in the JSON are likewise not validated by the LPLC2 routine.
- **Panel derivation:** the JSON does not expose a reproducible extraction manifest that maps each stored field to source rows, parser version, formula, and rounding rule. The other six panel rows' source summaries cannot be independently regenerated from the committed fixture set.
- **Dataset and terminology reconciliation:** source documentation and papers can report different counts because of release dates, inclusion rules, or what counts as a connection. The repository's approximate neuron/synapse constants and panel's type count should not be silently treated as a single harmonized census.
- **Scientific validation:** no external benchmark comparison, blinded reannotation, inter-rater audit, biological null model, uncertainty propagation, or independent replication is supplied. Passing parser/count assertions establishes only those assertions.
- **Scope of repository audit:** this whitepaper uses the current mainline source surface only. **1,163 remote refs have not been comprehensively reconciled**; no statement here certifies history, alternate refs, or all remote versions.

### Reproduction route (commands listed, not executed for this paper)

From the repository root, the focused offline report can be requested with:

```bash
python -m src.neuroscience.empirical_benchmark
```

The directly relevant test files can be requested with:

```bash
python -m pytest tests/test_neuroscience_empirical_benchmark.py tests/test_pillar1129_malecns_connectome_empirical_bridge.py -q
```

These are reproduction instructions, **not an execution receipt**. No tests or report commands are claimed as run for this whitepaper. The first command checks the LPLC2 extracts and panel consistency; it does not rebuild or validate all seven panel rows.

### Glossary

- **MaleCNS:** the adult male *Drosophila melanogaster* central nervous system connectome dataset, spanning brain and ventral nerve cord.
- **Neuron type:** a catalog grouping of neurons; a type-level connection aggregates across constituent cells and is not an individual-cell connection.
- **Partner table:** displayed upstream (input) or downstream (output) neuron-type rows and their reported synapse weights.
- **ROI:** region of interest used for anatomical summaries; ROI assignments can overlap.
- **Jaccard reciprocity:** intersection size divided by union size for the upstream and downstream type-name sets.
- **Extract hash:** SHA-256 of a committed local table extract; evidence that those local bytes match an expected digest, not a signature of source authenticity.
- **Source-summary reproduction:** recomputation of selected published/displayed summary values from already extracted source material.

### Source register and external references

1. **Reiser Lab, Cell Type Explorer — Male CNS dataset documentation and type index.** [Repository README](https://raw.githubusercontent.com/reiserlab/celltype-explorer-drosophila-male-cns/main/README.md), [LPLC2 source page](https://raw.githubusercontent.com/reiserlab/celltype-explorer-drosophila-male-cns/main/types/LPLC2.html), and [repository](https://github.com/reiserlab/celltype-explorer-drosophila-male-cns). **Role:** public catalog and table source surface for the bridge's page-level summaries. **Does not imply:** that the local extracts are complete, that current `main` matches the committed snapshot, or that the panel is a raw-data reanalysis.
2. **Berg et al. (2026), “Sexual dimorphism in the complete *Drosophila* male central nervous system connectome,” *Cell*.** [DOI: 10.1016/j.cell.2026.08.015](https://doi.org/10.1016/j.cell.2026.08.015); [PubMed record](https://pubmed.ncbi.nlm.nih.gov/42691995/). **Role:** peer-reviewed primary report of the whole male CNS connectome and its annotations; the title and dataset context anchor the biological resource. **Does not imply:** that this repository reconstructed that connectome, replicated the paper, or measured consciousness.
3. **Scheffer et al. (2020), “A connectome and analysis of the adult *Drosophila* central brain,” *eLife* 9:e57443.** [DOI: 10.7554/eLife.57443](https://doi.org/10.7554/eLife.57443). **Role:** an earlier public, dense adult-fly central-brain connectome precedent. **Does not imply:** identity with MaleCNS v1.0 (different dataset scope/sample) or independent validation of these LPLC2 summaries.
4. **Dorkenwald et al. / FlyWire Consortium (2024), “Neuronal wiring diagram of an adult brain,” *Nature* 634, 124–138.** [DOI: 10.1038/s41586-024-07558-y](https://doi.org/10.1038/s41586-024-07558-y). **Role:** peer-reviewed whole-brain adult female *Drosophila* wiring-diagram reference with a different dataset and reconstruction pipeline. **Does not imply:** a replication of MaleCNS, a direct comparison of these panel values, or any result about consciousness.

## Further reading

- Repository implementation and focused checks: [`empirical_benchmark.py`](../../../../src/neuroscience/empirical_benchmark.py), [Pillar 1129 bridge](../../../../src/core/pillar_1129_1168/pillar1129_malecns_connectome_empirical_bridge.py), and [empirical benchmark tests](../../../../tests/test_neuroscience_empirical_benchmark.py).
- Repository interpretation and formal-scope boundaries: [MaleCNS Connectome Bridge](../../../../4-IMPLICATIONS/brain/MALECNS_CONNECTOME_BRIDGE.md), [Tier 1 formal scope](../../../../proof/TIER_1_FORMAL.md), and [foundation reassessment](../../../../docs/TRUTH_LAYER.md#foundation-reassessment).
- External context: [Berg et al. (2026)](https://doi.org/10.1016/j.cell.2026.08.015), [Scheffer et al. (2020)](https://doi.org/10.7554/eLife.57443), and [Dorkenwald et al. (2024)](https://doi.org/10.1038/s41586-024-07558-y). These are context sources, not endorsements of this paper.

## Editorial gate certifications

1. **Uplift quality — PASS (editorial only).** The paper traces the data path and separates verified LPLC2 extract summaries from stored panel fields, making a useful evidence map beyond the source code alone. This is not a provenance-closure certificate: a future claim upgrade still requires pinned upstream content, fetch dates, checksums, and an extraction manifest for all seven pages.
2. **Factual and epistemic integrity — PASS (editorial only).** It distinguishes source-summary reproduction from raw-data reanalysis, independent replication, full connectome reconstruction, and physics/consciousness evidence; it states that tests were not run for this paper and records unresolved source and scope limits. A future methods upgrade requires rederiving every panel row and independently checking parser/schema assumptions, ROI overlap, rounding, and uncertainty.
3. **Human readability — PASS (editorial only).** A concise reader route, explicit step chain, evidence table, glossary, source register, further reading, and linked navigation are provided without upgrading the scientific claim. Any future consciousness or physics link must state separate measurements and competing hypotheses; connectome topology alone is not sufficient.

These are editorial certifications only—not scientific, legal, clinical, deployment, or external peer-review certifications. Internal editorial review remains pending; external peer review has not been performed.

## Index

- **Byte hashes and traceability:** [Evidence chain](#evidence-chain-step-by-step), [integrity gaps](#integrity-and-validation-gaps).
- **Connectome reconstruction:** [Claim boundaries](#four-claims-that-must-not-be-collapsed).
- **Consciousness / physics limits:** [Claim boundaries](#four-claims-that-must-not-be-collapsed).
- **LPLC2 summaries and label shuffle:** [Evidence table](#evidence-table), [Evidence chain](#evidence-chain-step-by-step).
- **Panel and bridge threshold:** [Evidence chain](#evidence-chain-step-by-step), [Evidence table](#evidence-table).
- **Reproduction commands:** [Reproduction route](#reproduction-route-commands-listed-not-executed-for-this-paper).
- **Sources and papers:** [Source register](#source-register-and-external-references), [Further reading](#further-reading).

*Theory, framework, and scientific direction: **ThomasCory Walker-Pearson**.*  
*Code architecture, test suites, document engineering, and synthesis: **GitHub Copilot** (AI).*
