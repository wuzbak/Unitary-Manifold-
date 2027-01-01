# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 357 — historical scale-dependence scenario.

The cited ACT r < 0.016 bound is unverified. The implemented exponent,
scale ranges and uniform log-scale averages are assumptions, not an
instrument response or a derived ratio of tensor and scalar spectra.
In particular, using the tensor tilt alone as the ratio's tilt has not been
justified against scalar running. These calculations cannot establish an
observational tension, a physical irreducibility result or a forecast.
"""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

__all__ = [
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    "PILLAR_STATUS",
    "ADJACENCY_TRACK_LABEL",
    # UM constants
    "R_UM", "N_S_UM", "K_CS", "N_W", "C_S",
    "K_PIVOT_MPC", "A_S_PLANCK",
    # ACT DR6 / BICEP constraints
    "R_ACT_DR6_95CL", "R_BICEP_95CL",
    "K_MIN_ACT_MPC", "K_MAX_ACT_MPC",
    "K_MIN_BICEP_MPC", "K_MAX_BICEP_MPC",
    # SO forecast
    "R_SO_SIGMA_5YR",
    # Functions
    "separation_guard",
    "tensor_spectral_index",
    "tensor_spectrum_running",
    "cs_beta_function",
    "r_running_alpha",
    "r_at_scale",
    "r_eff_for_experiment",
    "act_vs_bicep_tension_sigma",
    "scale_dependence_analysis",
    "so_resolution_forecast",
    "act_dr6_routing",
    "pillar357_summary",
]

PILLAR_NUMBER: int = 357
PILLAR_TITLE: str = (
    "ACT DR6 r-Tension: Scale-Dependent Tensor Spectrum Analysis "
    "and 2027 SO Resolution Protocol"
)
PILLAR_STATUS: str = "OBSERVATIONAL_COMPARISON_UNVERIFIED"
ADJACENCY_TRACK_LABEL: str = "HARDGATE_ADJACENT"

# ═══════════════════════════════════════════════════════════════════════════════
# Section 1 — UM constants
# ═══════════════════════════════════════════════════════════════════════════════

R_UM: float = 0.0315       # Braided UM tensor-to-scalar ratio (Pillar 97B/303)
N_S_UM: float = 0.9635     # UM CMB spectral index
K_CS: int = 74             # Chern-Simons level
N_W: int = 5               # Primary winding number
C_S: float = 12.0 / 37.0  # Braided sound speed

K_PIVOT_MPC: float = 0.05  # Pivot scale [Mpc⁻¹] (Planck convention)
A_S_PLANCK: float = 2.101e-9  # Planck 2018 scalar amplitude at k_pivot

# Historical scenario target, not a verified ACT constraint.
R_ACT_DR6_95CL: float = 0.016
K_MIN_ACT_MPC: float = 0.007    # ACT effective k_min [Mpc⁻¹]
K_MAX_ACT_MPC: float = 0.20     # ACT effective k_max [Mpc⁻¹]

# BICEP/Keck 2022 (BK18) tensor constraint
R_BICEP_95CL: float = 0.036     # 95% CL upper bound on r (BK18)
K_MIN_BICEP_MPC: float = 0.001  # BICEP effective k_min [Mpc⁻¹]
K_MAX_BICEP_MPC: float = 0.020  # BICEP effective k_max [Mpc⁻¹]

# Historical SO scenario sensitivity, not a verified forecast.
R_SO_SIGMA_5YR: float = 0.003

# Historical scenario aliases; no ACT likelihood or tension is established.
ACT_DR6_TENSION_SIGMA_LOW: float = 2.0
ACT_DR6_TENSION_SIGMA_CENTRAL: float = 2.5
ACT_DR6_TENSION_SIGMA_HIGH: float = 3.9


# ═══════════════════════════════════════════════════════════════════════════════
# Section 2 — Separation guard
# ═══════════════════════════════════════════════════════════════════════════════

def separation_guard() -> str:
    """Enforce adjacent-track boundary."""
    return (
        "HARDGATE_ADJACENT: Pillar 357 evaluates a historical scale scenario. "
        "It establishes no observational comparison or physical derivation. "
        "No framework derivation coverage is affected."
    )


# ═══════════════════════════════════════════════════════════════════════════════
# Section 3 — Tensor spectrum physics
# ═══════════════════════════════════════════════════════════════════════════════

def tensor_spectral_index(r: float = R_UM) -> float:
    """Assume the canonical single-field relation n_T = −r/8.

    Applicability to this model has not been established.

    Parameters
    ----------
    r : float
        Tensor-to-scalar ratio.

    Returns
    -------
    float
        Tensor spectral index n_T.
    """
    return -r / 8.0


def tensor_spectrum_running(r: float = R_UM) -> float:
    """Running of the tensor spectral index α_T = dn_T/d(ln k).

    For single-field slow-roll inflation:
        α_T = n_T × (n_s − 1 + r/8) = (−r/8) × (n_s − 1 + r/8)

    This is a second-order slow-roll quantity, typically O(10⁻³).

    Parameters
    ----------
    r : float
        Tensor-to-scalar ratio.

    Returns
    -------
    float
        Running α_T.
    """
    n_t = tensor_spectral_index(r)
    return n_t * (N_S_UM - 1.0 + r / 8.0)


def cs_beta_function() -> float:
    """Return a historical assumed coefficient, not a derived beta function."""
    return 1.0 / (2.0 * K_CS)


def r_running_alpha(r: float = R_UM) -> float:
    """Scale-dependence exponent α_r for r(k) = r_0 × (k/k_pivot)^α_r.

    Under the historical assumed coefficient:
        α_r = 2 × β_CS × (r_0 / k_CS)

    Parameters
    ----------
    r : float
        Pivot-scale tensor-to-scalar ratio.

    Returns
    -------
    float
        Running exponent α_r.
    """
    beta_cs = cs_beta_function()
    return 2.0 * beta_cs * (r / K_CS)


def r_at_scale(
    k_mpc: float,
    r_pivot: float = R_UM,
    k_pivot: float = K_PIVOT_MPC,
) -> float:
    """Evaluate the historical power-law scenario at scale k.

    Combines the standard n_T running with the CS-induced braid running:

        r(k) = r_pivot × (k/k_pivot)^{n_T + α_r}

    Parameters
    ----------
    k_mpc : float
        Scale in Mpc⁻¹.
    r_pivot : float
        r at the pivot scale.
    k_pivot : float
        Pivot scale in Mpc⁻¹.

    Returns
    -------
    float
        r(k).
    """
    if not math.isfinite(k_mpc) or k_mpc <= 0 or not math.isfinite(k_pivot) or k_pivot <= 0:
        raise ValueError("scales must be finite and positive")
    if not math.isfinite(r_pivot) or r_pivot < 0:
        raise ValueError("r_pivot must be finite and non-negative")
    n_t = tensor_spectral_index(r_pivot)
    alpha_r = r_running_alpha(r_pivot)
    exponent = n_t + alpha_r
    return r_pivot * (k_mpc / k_pivot) ** exponent


def r_eff_for_experiment(
    k_min: float,
    k_max: float,
    r_pivot: float = R_UM,
    k_pivot: float = K_PIVOT_MPC,
    n_pts: int = 200,
) -> float:
    """Compute a uniform log-scale scenario average, not an instrument response.

    Computes the log-k-weighted average of r(k):
        r_eff = exp[∫ d(ln k) ln r(k) / ∫ d(ln k)]

    For a power-law r(k) this gives the geometric mean.

    Parameters
    ----------
    k_min, k_max : float
        Scale range in Mpc⁻¹.
    r_pivot : float
        Pivot-scale r.
    k_pivot : float
        Pivot scale.
    n_pts : int
        Number of integration points.

    Returns
    -------
    float
        Effective r for the experiment.
    """
    if not math.isfinite(k_min) or not math.isfinite(k_max) or not 0 < k_min < k_max:
        raise ValueError("scales must be finite with 0 < k_min < k_max")
    if not math.isfinite(k_pivot) or k_pivot <= 0:
        raise ValueError("k_pivot must be finite and positive")
    if not math.isfinite(r_pivot) or r_pivot <= 0:
        raise ValueError("r_pivot must be finite and positive for a log average")
    if isinstance(n_pts, bool) or not isinstance(n_pts, int) or n_pts < 2:
        raise ValueError("n_pts must be an integer of at least two")
    ln_k_vals = [
        math.log(k_min) + i * (math.log(k_max) - math.log(k_min)) / (n_pts - 1)
        for i in range(n_pts)
    ]
    k_vals = [math.exp(lk) for lk in ln_k_vals]
    r_vals = [r_at_scale(k, r_pivot, k_pivot) for k in k_vals]
    # Log-average
    ln_r_sum = sum(math.log(rv) for rv in r_vals)
    return math.exp(ln_r_sum / n_pts)


def act_vs_bicep_tension_sigma(
    r_um: float = R_UM,
    r_act_95cl: float = R_ACT_DR6_95CL,
    r_bicep_95cl: float = R_BICEP_95CL,
) -> Dict[str, object]:
    """Withhold tension estimates; scenario limits do not specify likelihoods."""
    if not math.isfinite(r_um) or r_um < 0:
        raise ValueError("r_um must be finite and non-negative")
    if not all(math.isfinite(x) and x > 0 for x in (r_act_95cl, r_bicep_95cl)):
        raise ValueError("scenario targets must be finite and positive")
    return {
        "r_um": r_um,
        "scenario_act_target": r_act_95cl,
        "scenario_bicep_target": r_bicep_95cl,
        "r_act_dr6_95cl": None,
        "r_bicep_95cl": None,
        "sigma_act_approx": None,
        "tension_act_sigma": None,
        "tension_bicep_sigma": None,
        "status_act": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "status_bicep": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
    }


def scale_dependence_analysis() -> Dict[str, object]:
    """Evaluate the assumed power law at two historical scale ranges."""
    # Effective r at BICEP and ACT scales
    r_bicep_eff = r_eff_for_experiment(K_MIN_BICEP_MPC, K_MAX_BICEP_MPC)
    r_act_eff = r_eff_for_experiment(K_MIN_ACT_MPC, K_MAX_ACT_MPC)

    # Fractional change in r from BICEP to ACT scale
    r_ratio = r_act_eff / r_bicep_eff
    r_change_pct = abs(1.0 - r_ratio) * 100.0

    # Would need r_act_eff = r_ACT_bound to resolve tension
    required_ratio = R_ACT_DR6_95CL / R_UM
    actual_ratio = r_act_eff / R_UM

    # CS β-function values
    n_t = tensor_spectral_index()
    alpha_r = r_running_alpha()
    beta_cs = cs_beta_function()

    return {
        "n_T": n_t,
        "alpha_r": alpha_r,
        "beta_CS": beta_cs,
        "r_pivot": R_UM,
        "r_bicep_effective": r_bicep_eff,
        "r_act_effective": r_act_eff,
        "r_ratio_act_over_bicep": r_ratio,
        "r_change_percent": r_change_pct,
        "required_r_ratio_to_resolve": None,
        "scenario_target_ratio": required_ratio,
        "actual_r_ratio": actual_ratio,
        "can_scale_dependence_resolve_tension": None,
        "scope": "ASSUMED_POWER_LAW_SCENARIO_ONLY",
        "verdict": (
            "The assumed power law changes by {:.4f}% across the historical ranges. "
            "This is not an instrument-response or observational comparison.".format(r_change_pct)
        ),
    }


def so_resolution_forecast(
    r_so_sigma: float = R_SO_SIGMA_5YR,
    r_um: float = R_UM,
) -> Dict[str, object]:
    """Evaluate an assumed signal-to-noise ratio, not a verified forecast."""
    if not math.isfinite(r_um) or r_um < 0:
        raise ValueError("r_um must be finite and non-negative")
    if not math.isfinite(r_so_sigma) or r_so_sigma <= 0:
        raise ValueError("r_so_sigma must be finite and positive")
    detection_snr = r_um / r_so_sigma
    return {
        "r_um": r_um,
        "so_sigma_r": r_so_sigma,
        "detection_snr_if_correct": detection_snr,
        "scope": "HISTORICAL_SCENARIO_ONLY",
        "so_date": None,
        "routing": "BLOCKED_PENDING_INDEPENDENT_COMPARISON",
    }


def act_dr6_routing(
    r_measured: Optional[float] = None,
    r_sigma: Optional[float] = None,
) -> Dict[str, object]:
    """Withhold a tensor verdict until the comparison is independently audited.

    Parameters
    ----------
    r_measured : float, optional
        Measured value of r (SO DR1 when available).
    r_sigma : float, optional
        1σ uncertainty on measured r.

    Returns
    -------
    dict
    """
    if (r_measured is None) != (r_sigma is None):
        raise ValueError("r_measured and r_sigma must be supplied together")
    if r_measured is not None and not math.isfinite(r_measured):
        raise ValueError("r_measured must be finite")
    if r_sigma is not None and (not math.isfinite(r_sigma) or r_sigma <= 0):
        raise ValueError("r_sigma must be finite and positive")
    return {
        "r_measured": r_measured,
        "r_sigma": r_sigma,
        "r_um": R_UM,
        "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "current_tension_sigma": None,
        "label": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "tension_sigma": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "action": "Verify the likelihood, pivot, model and uncertainty before any claim update.",
    }


def pillar357_summary() -> Dict[str, object]:
    """Complete Pillar 357 summary."""
    analysis = scale_dependence_analysis()
    tension = act_vs_bicep_tension_sigma()
    so_forecast = so_resolution_forecast()
    routing = act_dr6_routing()

    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "status": PILLAR_STATUS,
        "track": ADJACENCY_TRACK_LABEL,
        "r_um": R_UM,
        "r_act_dr6_95cl": None,
        "r_bicep_95cl": R_BICEP_95CL,
        "scale_dependence": analysis,
        "tension_analysis": tension,
        "so_forecast": so_forecast,
        "routing": routing,
        "key_conclusion": (
            "The assumed power-law scenario is not an observational comparison "
            "or a physical irreducibility certificate."
        ),
        "separation_guard": separation_guard(),
    }
