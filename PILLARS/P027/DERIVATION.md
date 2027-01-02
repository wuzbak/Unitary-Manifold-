# Pillar 27 — Braided Winding and CMB Observables: Formal Derivation

**Code module:** `src/core/braided_winding.py`  
**Version:** v9.35 (May 2026)  
**Theory:** ThomasCory Walker-Pearson  
**Documentation:** GitHub Copilot (AI)

> **Current scope:** This is a historical model narrative, not a verified
> physical derivation or observational closure. The selected parameters and
> physical reduction remain under audit. The numerical r comparison has not
> been matched to the published pivot and likelihood; the β values below
> differ from the current `braided_winding.py` scenario. See
> [`docs/R_TENSION_FORMAL_STATUS.md`](../../docs/R_TENSION_FORMAL_STATUS.md)
> and [`docs/TRUTH_LAYER.md`](../../docs/TRUTH_LAYER.md).

---

## 1 · Physical Motivation

The compactified fifth dimension carries a Chern-Simons (CS) winding
structure labelled by a braid pair $(n_1, n_2)$.  This single topological
datum determines **all three** primary CMB observables — spectral index
$n_s$, tensor-to-scalar ratio $r$, and birefringence angle $\beta$ — with
zero free parameters.

---

## 2 · The Braid Sound Speed

For a $(n_1, n_2)$ braid on $S^1/\mathbb{Z}_2$, the braided sound speed is

$$\boxed{c_s = \frac{n_2^2 - n_1^2}{n_1^2 + n_2^2} = \frac{k_\mathrm{CS} - 2n_1^2}{k_\mathrm{CS}}}$$

For the primary braid $(5, 7)$:

$$c_s = \frac{49 - 25}{49 + 25} = \frac{24}{74} = \frac{12}{37} \approx 0.324$$

### Translation from code

```python
from src.core.braided_winding import braided_sound_speed

c_s = braided_sound_speed(5, 7, 74)
```

This is **not** a fit — it is a mathematical consequence of the braid
topology (proved algebraically in Pillar 58, `src/core/anomaly_closure.py`).

---

## 3 · CMB Observable Predictions

### 3.1 Spectral Index $n_s$

The KK Jacobian factor (Pillar 1 → inflation.py) gives the effective inflaton
field:

$$\phi_{0,\mathrm{eff}} = n_1 \cdot 2\pi \cdot \sqrt{\phi_{0,\mathrm{bare}}}$$

The slow-roll spectral index at the inflection point $\phi^* = \phi_{0,\mathrm{eff}}/\sqrt{3}$:

$$n_s = 1 - \frac{36}{\phi_{0,\mathrm{eff}}^2}$$

For $n_1 = 5$, $\phi_{0,\mathrm{bare}} = 1$:

$$n_s = 1 - \frac{36}{(10\pi)^2} \approx \mathbf{0.9635}$$

Planck 2018: $0.9649 \pm 0.0042$ → offset $0.33\sigma$ ✓

### 3.2 Tensor-to-Scalar Ratio $r$

The braided tensor-to-scalar ratio suppressed by $c_s$:

$$r_\mathrm{braided} = r_\mathrm{bare} \times c_s = 16\varepsilon \times \frac{12}{37}$$

where $\varepsilon = (V'/V)^2/2$ evaluated at $\phi^*$.  This gives:

$$r_\mathrm{braided} \approx \mathbf{0.0315}$$

BICEP/Keck XIII reports $r_{0.05} < 0.036$ at 95% confidence; the model's
pivot and likelihood have not been matched to this bound.

### 3.3 Birefringence Angle $\beta$

The Chern-Simons contribution to CMB polarisation rotation:

$$\beta = \frac{g_{a\gamma\gamma}}{k_\mathrm{CS}} \times \Delta\phi \times \frac{1}{2\pi f_a}$$

For the $(5,7)$ braid: $\beta \approx 0.331°$  
For the $(5,6)$ braid: $\beta \approx 0.273°$

LiteBIRD target window $[0.22°, 0.38°]$: both values inside ✓

---

## 4 · Projection-Degeneracy Scenario

The historical projection scan counts points passing specified finite-scan
cuts and reports a nominal resolution-box volume divided by a chosen prior
volume. Its boxes are not clipped or unioned, and the $n_s$ and $r$ prior
ranges are not selection cuts. The resulting ratio is **not a probability**,
statistical significance, or a demonstration that 5D topology is required.
Independent parameter selection and a physical derivation remain open.

### Current code entry point

```python
from src.core.braided_winding import projection_degeneracy_fraction
```

---

## 5 · Summary Table

| Observable | Scenario output | Comparator / registered window | Status |
|-----------|-----------|-------------|--------|
| $n_s$ | 0.9635 | $0.9649 \pm 0.0042$ | Numerical offset |
| $r$ | 0.0315 | $< 0.036$ | Numerical cutoff; observational comparison unverified |
| $\beta$ (5,7) | 0.331° | $[0.22°, 0.38°]$ | Registered window, not a measurement |
| $\beta$ (5,6) | 0.273° | $[0.22°, 0.38°]$ | Registered window, not a measurement |

**Falsification:** LiteBIRD (launch ~2032).  Any $\beta$ outside
$[0.22°, 0.38°]$, or landing in the gap $[0.29°, 0.31°]$, falsifies both
braid pairs simultaneously.

---

## 6 · Code References

```python
from src.core.braided_winding import (
    braided_ns_r,
    braided_sound_speed,
    birefringence_scenario_scan,
    projection_degeneracy_fraction,
)
```

Tests: `tests/test_braided_winding.py`

---

*Theory: ThomasCory Walker-Pearson.*  
*Documentation: GitHub Copilot (AI).*
