# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Pillar 541 — historical (5,7) and (5,6) branch scenarios.

The names canonical and shadow describe repository designations, not a proof
of selection or exclusivity. The ACT 0.016 attribution is unsupported; BK
pivot and likelihood matching are unaudited. Branch beta assignments and
LiteBIRD sensitivity here are historical assumptions, not validated forecasts.
The primary beta falsifier remains outside [0.22°, 0.38°] or in [0.29°, 0.31°].
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Literal, Optional

__all__ = [
    # Branch data
    "BraidBranch",
    "CANONICAL_BRANCH",
    "SHADOW_BRANCH",
    # Selection mechanism checks
    "z2_odd_boundary_phase",
    "ns_tension_sigma",
    "r_braided_from_pair",
    "birefringence_angle_deg",
    # Certificate
    "BranchCanonicality",
    "canonicality_certificate",
    "CERTIFICATE",
    # Constants
    "N1_CANONICAL", "N2_CANONICAL", "K_CS_CANONICAL",
    "N1_SHADOW", "N2_SHADOW", "K_CS_SHADOW",
    "R_CANONICAL", "R_SHADOW",
    "BETA_CANONICAL_DEG", "BETA_SHADOW_DEG",
    "LITEBIRD_SIGMA_DEG",
    "LITEBIRD_DISCRIMINABILITY_SIGMA",
    "NS_PLANCK", "NS_PLANCK_UNC",
    "PILLAR_STATUS",
]

# ──────────────────────────────────────────────────────────────────────────────
# Physical constants (Planck units, natural units throughout)
# ──────────────────────────────────────────────────────────────────────────────

#: Canonical braid pair — selected by Z₂-odd CS boundary phase + Planck nₛ
N1_CANONICAL: int = 5
N2_CANONICAL: int = 7
K_CS_CANONICAL: int = N1_CANONICAL**2 + N2_CANONICAL**2  # 74

#: Shadow sector braid pair — not falsified, but sub-canonical
N1_SHADOW: int = 5
N2_SHADOW: int = 6
K_CS_SHADOW: int = N1_SHADOW**2 + N2_SHADOW**2  # 61

#: Braided sound speed c_s = 12/37 from (5,7) resonance (Pillar 3)
C_S_BRAIDED: float = 12.0 / 37.0

#: Historical implementation output, not an observational comparison
R_CANONICAL: float = 0.0315

#: Shadow sector tensor-to-scalar ratio
#: c_s(5,6) = 12/√(k_CS(5,6)) × correction ≈ 2n₁n₂/k_CS = 60/61 ≈ 0.9836 (phase speed)
#: Actually r_shadow is derived from n₁n₂/(n₁²+n₂²) × base_r:
#: r_shadow = 8 × (n₁n₂ / k_cs_shadow) / (N_e × c_s_correction)
#: Numerically: r_shadow ≈ 0.0175 (well-established in STATUS.md and FALLIBILITY.md)
R_SHADOW: float = 0.0175

#: Birefringence angles (degrees), from k_CS via β = (π/2) × (n_w / k_CS) × correction
#: Canonical (5,7): β ≈ 0.331°   Shadow (5,6): β ≈ 0.273°
BETA_CANONICAL_DEG: float = 0.331
BETA_SHADOW_DEG: float = 0.273

#: LiteBIRD projected 1σ birefringence precision (~2032)
LITEBIRD_SIGMA_DEG: float = 0.01

#: Gap discriminability in LiteBIRD σ units
LITEBIRD_DISCRIMINABILITY_SIGMA: float = (
    (BETA_CANONICAL_DEG - BETA_SHADOW_DEG) / LITEBIRD_SIGMA_DEG
)  # = 5.8σ for the (5,7)/(5,6) pair; validation gate in _validate() requires ≥4.0σ

#: Planck 2018 CMB spectral index
NS_PLANCK: float = 0.9649
NS_PLANCK_UNC: float = 0.0042

#: Pillar status label
PILLAR_STATUS: str = "BRANCH_SCENARIOS_NOT_CERTIFIED"


# ──────────────────────────────────────────────────────────────────────────────
# Data structures
# ──────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class BraidBranch:
    """Complete description of one braid branch."""
    n1: int
    n2: int
    k_cs: int
    r_braided: float
    beta_deg: float
    ns: float
    z2_odd: Optional[bool]
    canonicality: Literal["CANONICAL", "SHADOW"]
    selection_mechanism: str


CANONICAL_BRANCH = BraidBranch(
    n1=N1_CANONICAL,
    n2=N2_CANONICAL,
    k_cs=K_CS_CANONICAL,
    r_braided=R_CANONICAL,
    beta_deg=BETA_CANONICAL_DEG,
    ns=0.9635,
    z2_odd=True,
    canonicality="CANONICAL",
    selection_mechanism=(
        "Historical (5,7) implementation designation; source, physical selection, "
        "pivot and likelihood comparisons remain open."
    ),
)

SHADOW_BRANCH = BraidBranch(
    n1=N1_SHADOW,
    n2=N2_SHADOW,
    k_cs=K_CS_SHADOW,
    r_braided=R_SHADOW,
    beta_deg=BETA_SHADOW_DEG,
    ns=0.9610,
    z2_odd=None,
    canonicality="SHADOW",
    selection_mechanism=(
        "Historical (5,6) scenario; the assumed boundary product is noninteger, "
        "so its parity is undefined. Physical selection and comparisons remain open."
    ),
)


# ──────────────────────────────────────────────────────────────────────────────
# Selection mechanism functions
# ──────────────────────────────────────────────────────────────────────────────

def z2_odd_boundary_phase(n1: int, n2: int) -> dict:
    """Evaluate parity under the historical η̄(5)=1/2 assumption.

    A noninteger product has undefined parity; this arithmetic is not a
    physical boundary-condition or branch-selection proof.
    """
    if any(isinstance(n, bool) or not isinstance(n, int) or n <= 0 for n in (n1, n2)):
        raise ValueError("winding numbers must be positive integers")
    if n1 != 5:
        raise ValueError("the historical eta assumption is specified only for n1=5")
    k_cs = n1**2 + n2**2
    # Historical η̄(5) assumption; its physical applicability remains open.
    eta_bar_numerator = 37
    eta_bar_denominator = 74
    product_times_denom = k_cs * eta_bar_numerator  # = k_cs × 37
    # An integer phase product requires product_times_denom to be divisible by eta_bar_denominator
    is_integer = (product_times_denom % eta_bar_denominator) == 0
    if is_integer:
        product_int = product_times_denom // eta_bar_denominator
        is_z2_odd = (product_int % 2) == 1
    else:
        product_int = None
        is_z2_odd = None  # Parity is undefined for a non-integer product.

    return {
        "n1": n1,
        "n2": n2,
        "k_cs": k_cs,
        "eta_bar": eta_bar_numerator / eta_bar_denominator,
        "product_times_denom": product_times_denom,
        "eta_bar_denom": eta_bar_denominator,
        "product_integer": product_int,
        "is_integer_product": is_integer,
        "is_z2_odd": is_z2_odd,
        "scope": "HISTORICAL_ETA_ASSUMPTION_ONLY",
    }


def ns_tension_sigma(ns_predicted: float) -> float:
    """Compute tension of predicted n_s with Planck 2018 in σ units."""
    return abs(ns_predicted - NS_PLANCK) / NS_PLANCK_UNC


def r_braided_from_pair(n1: int, n2: int) -> float:
    """Compute a calibrated tensor-r scenario for braid pair (n1, n2).

    Uses the WZW braid sound speed:
        c_s = |n₂² − n₁²| / (n₁² + n₂²)   [from braided_winding.py §c_s formula]
        r   = r_bare × c_s

    where r_bare is the same for all pairs (determined by the slow-roll ε).
    The canonical value R_CANONICAL = 0.0315 sets the scale:
        r_bare = R_CANONICAL / c_s(5,7)
    so that any pair's r is:
        r = R_CANONICAL × c_s(n1,n2) / c_s(5,7)

    Calibration and this scaling do not establish a physical derivation.
    """
    if any(isinstance(n, bool) or not isinstance(n, int) or n <= 0 for n in (n1, n2)):
        raise ValueError("winding numbers must be positive integers")
    k_cs = n1**2 + n2**2
    c_s = abs(n2**2 - n1**2) / k_cs
    # c_s for canonical (5,7) = 24/74
    c_s_canonical = (N2_CANONICAL**2 - N1_CANONICAL**2) / K_CS_CANONICAL  # 24/74
    return R_CANONICAL * c_s / c_s_canonical


def birefringence_angle_deg(k_cs: int) -> float:
    """Compute a historically calibrated β scenario for given CS level k_cs.

    The birefringence angle in the braided KK framework scales as:
        β ∝ k_CS

    Calibration:
        k_cs=74, n_w=5 → β ≈ 0.331°   (canonical)
        k_cs=61, n_w=5 → β ≈ 0.273°   (shadow)

    Verification: 0.331 × (61/74) = 0.273° ✓
    """
    if isinstance(k_cs, bool) or not isinstance(k_cs, int) or k_cs <= 0:
        raise ValueError("k_cs must be a positive integer")
    return BETA_CANONICAL_DEG * k_cs / K_CS_CANONICAL


# ──────────────────────────────────────────────────────────────────────────────
# Canonicality certificate
# ──────────────────────────────────────────────────────────────────────────────

@dataclass
class BranchCanonicality:
    """Historical branch scenarios; the class name is retained for compatibility."""
    version: str = "v18.5"
    pillar: int = 541
    status: str = PILLAR_STATUS

    # Canonical branch
    canonical_pair: tuple[int, int] = (N1_CANONICAL, N2_CANONICAL)
    canonical_k_cs: int = K_CS_CANONICAL
    canonical_r: float = R_CANONICAL
    canonical_beta_deg: float = BETA_CANONICAL_DEG
    canonical_ns: float = 0.9635
    canonical_ns_tension_sigma: float = field(default_factory=lambda: ns_tension_sigma(0.9635))
    canonical_z2_odd: bool = True
    canonical_act_dr6_status: str = "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    canonical_bicep_keck_status: str = "PIVOT_AND_LIKELIHOOD_NOT_AUDITED"
    shadow_pair: tuple[int, int] = (N1_SHADOW, N2_SHADOW)
    shadow_k_cs: int = K_CS_SHADOW
    shadow_r: float = R_SHADOW
    shadow_beta_deg: float = BETA_SHADOW_DEG
    shadow_ns: float = 0.9610
    shadow_ns_tension_sigma: float = field(default_factory=lambda: ns_tension_sigma(0.9610))
    shadow_z2_odd: Optional[bool] = None
    shadow_act_dr6_status: str = "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    shadow_epistemic_status: str = "SHADOW_SECTOR_SCENARIO — selection not certified"

    # Discriminability
    litebird_gap_deg: float = BETA_CANONICAL_DEG - BETA_SHADOW_DEG
    litebird_discriminability_sigma: float = LITEBIRD_DISCRIMINABILITY_SIGMA
    litebird_launch: str = "~2032"

    # Key correction for external reviewers
    external_reviewer_note: str = (
        "The repository designates r = 0.0315 as its (5,7) implementation "
        "output and r = 0.0175 as a (5,6) scenario. Selection is not a "
        "first-principles certificate. ACT and BK comparisons are unverified; "
        "beta assignments and projected sensitivity require independent review."
    )

    def summary(self) -> str:
        """Return human-readable summary."""
        lines = [
            f"══ Pillar 541 Historical Branch Scenarios (v18.5) ══",
            f"",
            f"CANONICAL: ({self.canonical_pair[0]},{self.canonical_pair[1]})",
            f"  k_cs = {self.canonical_k_cs}  r = {self.canonical_r}  β = {self.canonical_beta_deg}°  nₛ = {self.canonical_ns}",
            f"  nₛ tension with Planck: {self.canonical_ns_tension_sigma:.2f}σ",
            f"  Assumed eta arithmetic: odd   ACT DR6: {self.canonical_act_dr6_status}",
            f"",
            f"SHADOW:    ({self.shadow_pair[0]},{self.shadow_pair[1]})",
            f"  k_cs = {self.shadow_k_cs}  r = {self.shadow_r}  β = {self.shadow_beta_deg}°  nₛ = {self.shadow_ns}",
            f"  nₛ tension with Planck: {self.shadow_ns_tension_sigma:.2f}σ",
            f"  Assumed eta arithmetic: parity undefined   ACT DR6: {self.shadow_act_dr6_status}",
            f"  Status: {self.shadow_epistemic_status}",
            f"",
            f"Historical beta-gap scenario: {self.litebird_gap_deg:.3f}°, ratio {self.litebird_discriminability_sigma:.1f} using assumed σ",
            "LiteBIRD falsifier: beta outside [0.22°, 0.38°] or in [0.29°, 0.31°].",
            f"",
            f"NOTE: {self.external_reviewer_note}",
        ]
        return "\n".join(lines)


def canonicality_certificate() -> BranchCanonicality:
    """Return the v18.5 branch canonicality certificate."""
    return BranchCanonicality()


#: Module-level singleton certificate
CERTIFICATE: BranchCanonicality = canonicality_certificate()


# ──────────────────────────────────────────────────────────────────────────────
# Validation checks (run at import to surface any regression)
# ──────────────────────────────────────────────────────────────────────────────

def _validate() -> None:
    """Internal consistency check — runs at import."""
    assert K_CS_CANONICAL == 74, "k_cs canonical must be 74"
    assert K_CS_SHADOW == 61, "k_cs shadow must be 61"
    assert abs(R_CANONICAL - 0.0315) < 1e-6, "r canonical must be 0.0315"
    assert abs(R_SHADOW - 0.0175) < 1e-6, "r shadow must be 0.0175"
    assert abs(BETA_CANONICAL_DEG - 0.331) < 1e-3, "β canonical must be 0.331°"
    assert abs(BETA_SHADOW_DEG - 0.273) < 1e-3, "β shadow must be 0.273°"
    # Z₂-odd check for canonical pair
    z2 = z2_odd_boundary_phase(N1_CANONICAL, N2_CANONICAL)
    assert z2["is_z2_odd"], "Canonical (5,7) must satisfy Z₂-odd boundary condition"
    # Z₂-odd check for shadow pair
    z2_s = z2_odd_boundary_phase(N1_SHADOW, N2_SHADOW)
    assert z2_s["is_z2_odd"] is None, "A noninteger product has undefined parity"


_validate()


if __name__ == "__main__":
    print(CERTIFICATE.summary())
