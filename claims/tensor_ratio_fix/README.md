# r calculation status: implementation output; observational comparison unverified

> **Current provenance status:** `src/core/braided_winding.py` computes
> r_braided ≈ 0.0315 from its declared inputs; that output is not, by itself,
> a verified physical derivation. BICEP/Keck XIII reports
> r_0.05 < 0.036 at 95% CL (arXiv:2110.00483), but pivot/likelihood
> compatibility has not been audited. The previously repeated ACT DR6
> r < 0.016 citation points to an unrelated glaucoma-imaging paper
> (arXiv:2403.05702), so the associated observational HIGH_TENSION label is
> unverified. The prior claim and derived statuses below are historical until
> the observational source and conflicting suppression formulas are resolved.

---

## What the repository code computes

For the declared winding input n_w = 5, the bare single-mode implementation
returns

```
r_bare = 0.0973   (implementation output, φ₀_eff = 5·2π ≈ 31.42)
```

The braided implementation then applies `r_braided = r_bare * c_s`, with
`c_s = 12/37`, yielding approximately 0.0315. These are implementation
outputs; neither is by itself a verified physical derivation. BICEP/Keck XIII
reports `r_0.05 < 0.036` at 95% CL, but pivot and likelihood compatibility
with the braided output has not been audited. The previously cited ACT DR6
`r < 0.016` bound is unverified, so this file does not claim an established
observational tension.

The table below is a historical scan of bare-r outputs. Its comparison column
does not establish observational compatibility or tension; the model
observable, pivot, and likelihood must first be reconciled.

| n_w | φ₀_eff | nₛ     | Historical σ from Planck | r_bare | Legacy comparison only |
|-----|--------|--------|--------------------------|--------|------------------------|
| 4   | 25.13  | 0.955  | −2.3 σ                   | 0.149  | Not classified         |
| **5** | **31.42** | **0.964** | **+0.0 σ** | **0.097** | Not classified |
| 6   | 37.70  | 0.970  | +1.3 σ                   | 0.067  | Not classified         |
| 9   | 56.55  | 0.983  | +4.3 σ                   | 0.030  | Not classified         |

The scan's historical classification in `BIG_QUESTIONS.md` (Q18) is not
current evidence for an observed tensor tension.

## What remains to establish

Before making an observational claim, the physical derivation of the braided
observable, its tensor pivot, and its likelihood conventions must be audited
against a valid primary source. Until then, the ACT-based HIGH_TENSION label
and historical falsification language remain unverified.

## Future falsification protocol

No pre-registered tensor falsification threshold is asserted here. Establish
one only after resolving the model observable, pivot, primary likelihood, and
confidence rule; do not treat the legacy `0.036` or `0.016` comparisons as a
verified protocol.

## Minimal code path

```python
from src.core.inflation import ns_from_phi0, effective_phi0_kk

phi0_eff = effective_phi0_kk(1.0, n_winding=5)  # = 5 · 2π ≈ 31.42
ns, r, eps, eta = ns_from_phi0(phi0_eff)
print(f"ns = {ns:.4f},  r = {r:.4f}")           # ns=0.9635, r=0.0973
```

This snippet confirms only the output of the bare-r implementation, not
observational tension or the validity of its physical derivation.

The historical winding scan is not a current falsification test. Re-run it only
after the physical observable and empirical comparison have been reconciled.

## Source

- `src/core/inflation.py`: `ns_from_phi0()`, `effective_phi0_kk()`
- `BIG_QUESTIONS.md`: Q18 (historical tensor-to-scalar claim; reassessment required)
- BICEP/Keck 2022: arXiv:2110.00483
