# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
# SPDX-License-Identifier: LicenseRef-DefensivePublicCommons-1.0
"""
cmbs4_ns_r_joint_falsifier.py — historical CMB-S4 n_s-r scenarios (v10.30).

═══════════════════════════════════════════════════════════════════════════
PURPOSE
═══════════════════════════════════════════════════════════════════════════
Historical sensitivity values and bands are assumptions, not validated
forecast or theory uncertainties. The model's pivot, physical derivation and
observational likelihood have not been reconciled. A BK XIII upper limit is
not a Gaussian measurement and cannot provide an automatic joint verdict.
Inputs are validated, but observational decisions and claim changes are
withheld pending independent source and likelihood review.

Theory, framework, and scientific direction: ThomasCory Walker-Pearson.
Code architecture, test suites, document engineering, and synthesis:
GitHub Copilot (AI).
"""
from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

__all__ = [
    "UM_NS",
    "UM_R",
    "NS_PDG",
    "NS_SIGMA_PLANCK",
    "NS_SIGMA_CMBS4",
    "R_BICEP_UPPER",
    "R_SIGMA_CMBS4",
    "NS_FALSIFICATION_WINDOW",
    "R_FALSIFICATION_LOWER",
    "ns_tension",
    "r_tension",
    "joint_ns_r_verdict",
    "cmbs4_signal_ellipse",
    "cmbs4_readiness_report",
]

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: UM CMB predictions
UM_NS: float = 0.9635
UM_R: float = 0.0315

#: Current observational constraints
NS_PDG: float = 0.9649
NS_SIGMA_PLANCK: float = 0.0042
R_BICEP_UPPER: float = 0.036

#: Projected CMB-S4 precisions (~2030)
NS_SIGMA_CMBS4: float = 0.002
R_SIGMA_CMBS4: float = 0.001

#: UM falsification window for n_s (must lie within at < 0.001 precision)
NS_FALSIFICATION_WINDOW: Tuple[float, float] = (0.955, 0.972)

#: Falsification threshold for r (r < this at > 3σ → FALSIFIED)
R_FALSIFICATION_LOWER: float = 0.010


# ---------------------------------------------------------------------------
# Functions
# ---------------------------------------------------------------------------


def ns_tension(ns_obs: float, ns_sigma: float) -> Dict[str, object]:
    """Calculate a conditional n_s distance, without a physical verdict."""
    if not math.isfinite(ns_obs) or not math.isfinite(ns_sigma) or ns_sigma <= 0:
        raise ValueError("n_s and its positive uncertainty must be finite.")
    tension = abs(UM_NS - ns_obs) / ns_sigma
    in_window = NS_FALSIFICATION_WINDOW[0] <= ns_obs <= NS_FALSIFICATION_WINDOW[1]

    return {
        "ns_obs": ns_obs,
        "ns_sigma": ns_sigma,
        "ns_um": UM_NS,
        "tension_sigma": tension,
        "in_falsification_window": in_window,
        "falsified": None,
        "window": NS_FALSIFICATION_WINDOW,
        "scope": "Conditional Gaussian arithmetic and historical window, not an observational verdict.",
    }


def r_tension(r_obs: float, r_sigma: float) -> Dict[str, object]:
    """Validate a tensor measurement scenario and withhold the comparison."""
    if not math.isfinite(r_obs) or not math.isfinite(r_sigma) or r_sigma <= 0:
        raise ValueError("r and its positive uncertainty must be finite.")
    return {
        "r_obs": r_obs,
        "r_sigma": r_sigma,
        "r_um": UM_R,
        "tension_sigma": None,
        "falsified_too_low": None,
        "falsified_too_high": None,
        "falsified": None,
        "r_3sigma_upper": None,
        "r_3sigma_lower": None,
        "scope": "No pivot-matched likelihood or validated tensor comparison is supplied.",
    }


def joint_ns_r_verdict(
    ns_obs: float,
    ns_sigma: float,
    r_obs: float,
    r_sigma: float,
    experiment: str = "CMB-S4",
    year: int = 2030,
) -> Dict[str, object]:
    """Validate inputs and withhold the joint observational decision."""
    ns_result = ns_tension(ns_obs, ns_sigma)
    r_result = r_tension(r_obs, r_sigma)
    return {
        "experiment": experiment,
        "year": year,
        "measurement": {
            "ns_obs": ns_obs, "ns_sigma": ns_sigma,
            "r_obs": r_obs, "r_sigma": r_sigma,
        },
        "ns_result": ns_result,
        "r_result": r_result,
        "joint_sigma": None,
        "route": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "status": "NOT_ASSESSED",
        "reason": ["A matched pivot, physical model, covariance and likelihood require independent review."],
        "action": "Review primary sources and likelihood; do not change claim status automatically.",
        "claim_update_authorized": False,
    }


def cmbs4_signal_ellipse() -> Dict[str, object]:
    """Return historical illustrative bands, not a validated error ellipse."""
    ns_theory_sigma = 0.001  # theoretical uncertainty on UM n_s
    r_theory_sigma = 0.002   # theoretical uncertainty on UM r

    return {
        "centre_ns": UM_NS,
        "centre_r": UM_R,
        "scope": "Historical assumed bands and sensitivity values; not calibrated theory or instrument uncertainties.",
        "ns_theory_sigma": ns_theory_sigma,
        "r_theory_sigma": r_theory_sigma,
        "ns_1sigma_band": (UM_NS - ns_theory_sigma, UM_NS + ns_theory_sigma),
        "ns_2sigma_band": (UM_NS - 2*ns_theory_sigma, UM_NS + 2*ns_theory_sigma),
        "r_1sigma_band": (UM_R - r_theory_sigma, UM_R + r_theory_sigma),
        "r_2sigma_band": (UM_R - 2*r_theory_sigma, UM_R + 2*r_theory_sigma),
        "cmbs4_ns_sigma": NS_SIGMA_CMBS4,
        "cmbs4_r_sigma": R_SIGMA_CMBS4,
        "detectability_ns": (
            f"CMB-S4 σ_ns = {NS_SIGMA_CMBS4} vs UM offset from Planck: "
            f"{abs(UM_NS - NS_PDG):.4f} ({abs(UM_NS - NS_PDG)/NS_SIGMA_CMBS4:.1f}σ). "
            f"Conditional arithmetic only; no observational conclusion."
        ),
        "detectability_r": (
            f"CMB-S4 σ_r = {R_SIGMA_CMBS4}; UM r = {UM_R}. "
            f"Historical sensitivity scenario; detection and falsification are not assessed."
        ),
    }


def cmbs4_readiness_report() -> Dict[str, object]:
    """Return the historical scenario inventory, not an observational receipt."""
    current_verdict = {
        "route": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "status": "NOT_ASSESSED",
        "reason": ["No pivot-matched joint likelihood has been supplied."],
        "claim_update_authorized": False,
    }

    # Three CMB-S4 projection scenarios
    scenarios_s4 = [
        joint_ns_r_verdict(0.9635, 0.002, 0.0315, 0.001, "CMB-S4 best-case (UM exact)", 2030),
        joint_ns_r_verdict(0.9649, 0.002, 0.020, 0.001, "CMB-S4 Planck+r-detection", 2030),
        joint_ns_r_verdict(0.970, 0.002, 0.008, 0.001, "CMB-S4 worst-case (n_s high, r low)", 2030),
    ]

    return {
        "version": "v10.30",
        "title": "CMB-S4 Joint n_s-r Falsifier Readiness Report",
        "scope": "Historical synthetic scenarios; no observational or preregistration readiness is established.",
        "um_predictions": {"ns": UM_NS, "r": UM_R},
        "current_status": current_verdict,
        "cmbs4_expected_year": 2030,
        "cmbs4_expected_sigma_ns": NS_SIGMA_CMBS4,
        "cmbs4_expected_sigma_r": R_SIGMA_CMBS4,
        "signal_ellipse": cmbs4_signal_ellipse(),
        "projection_scenarios": scenarios_s4,
        "falsification_conditions": [],
        "command": (
            "from src.core.cmbs4_ns_r_joint_falsifier import joint_ns_r_verdict; "
            "print(joint_ns_r_verdict(ns_obs, ns_sigma, r_obs, r_sigma))"
        ),
    }
