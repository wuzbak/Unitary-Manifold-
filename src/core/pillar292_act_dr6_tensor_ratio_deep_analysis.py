# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 292 — conditional tensor-r scenario analysis (adjacent track).

The historical ACT ``r < 0.016`` attribution is unverified: its cited
arXiv:2403.05702 is unrelated. The retained target and correction formulas are
scenario inputs, not an observational constraint or proof of a 5D-EFT bound.
Model formulas, the observational pivot, likelihood and uncertainty require
independent reconciliation before any empirical verdict or decision rule.
"""
from __future__ import annotations

import math
from typing import Dict, List

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    "UM_R_LEAD",
    "R_SCENARIO_TARGET",
    "ACT_DR6_R_UPPER_95",
    "P2_FALSIFIER_THRESHOLD",
    "CMBS4_CONSISTENT_THRESHOLD",
    "CMBS4_FALSIFIED_THRESHOLD",
    "N_W",
    "M_W",
    "K_CS",
    "PHI0",
    "C_NLO",
    "separation_guard",
    "um_r_leading",
    "nlo_braid_correction",
    "nonminimal_kk_coupling_correction",
    "combined_minimum_r",
    "act_dr6_tension_verdict",
    "cmbs4_preregistered_routing",
    "deep_analysis_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 292
PILLAR_TITLE: str = "ACT DR6 Tensor Ratio Deep Analysis"

# UM hardgated constants
N_W: int = 5          # winding number
M_W: int = 7          # second braid winding number
K_CS: int = 74        # Chern-Simons level = 5² + 7²
PHI0: float = 1.0     # FTUM fixed point
C_S: float = 12.0 / 37.0   # braided sound speed

# Historical nominal r used as a model input
UM_R_LEAD: float = 0.0315

# NLO correction coefficient (from Euclidean CS action ratio k_eff(7,9)/k_eff(5,7))
# k_eff(n,m) = n² + m²; ratio = (7²+9²)/(5²+7²) = 130/74 ≈ 1.757
# Δr_NLO = −(k_eff_NLO / k_eff_lead − 1) × r_lead / K_CS ≈ −0.0009 (conservatively c_NLO=2)
C_NLO: float = 2.0

# Legacy API alias; 0.016 is a hypothetical target, not a verified ACT limit.
R_SCENARIO_TARGET: float = 0.016
ACT_DR6_R_UPPER_95: float = R_SCENARIO_TARGET

# P2 falsifier (hardgated)
P2_FALSIFIER_THRESHOLD: float = 0.010  # r < 0.010 at ≥3σ measured

# CMB-S4 preregistered routing thresholds
CMBS4_CONSISTENT_THRESHOLD: float = 0.020    # r ≥ 0.020 → CONSISTENT
CMBS4_FALSIFIED_THRESHOLD: float = 0.010     # r < 0.010 at ≥3σ → FALSIFIED


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 292."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_hardgate_module": False,
        "alters_falsifier_window": False,
        "extends_pillar": 288,
        "dataset": "NO_VERIFIED_TENSOR_DATASET",
        "analysis_type": "CONDITIONAL_TENSOR_RATIO_SCENARIO",
    }


def um_r_leading() -> Dict[str, object]:
    """Return the historical nominal input and separate analytic proxy.

    ``r_analytic`` is calculated here; ``r_hardgated`` is a separately
    supplied historical constant. Their agreement is not assumed.
    """
    phi0_eff = N_W * 2.0 * math.pi * PHI0
    epsilon_lead = 1.0 / (2.0 * phi0_eff ** 2)
    # Braided correction: braid_factor = (c_s)^2 / (2π/n_w)^2 × K_CS/37
    braid_factor = (C_S ** 2 * K_CS) / (37.0 * (2.0 * math.pi / N_W) ** 2)
    r_analytic = 16.0 * epsilon_lead * braid_factor
    return {
        "phi0_eff": phi0_eff,
        "epsilon_leading": epsilon_lead,
        "braid_factor": braid_factor,
        "r_analytic": r_analytic,
        "r_hardgated": UM_R_LEAD,
        "source": "Historical nominal input; physical derivation and observable reconciliation open",
    }


def nlo_braid_correction() -> Dict[str, object]:
    """Evaluate the historical NLO braid correction formula.

    The next-to-leading braid pair (7, 9) contributes at subleading order:
        k_eff_NLO = 7² + 9² = 49 + 81 = 130
        k_eff_lead = 5² + 7² = 25 + 49 = 74

    The NLO suppression is ∝ (k_eff_NLO - k_eff_lead) / K_CS:
        Δr_NLO = −C_NLO × r_lead × (k_eff_NLO / k_eff_lead - 1) / K_CS

    Its status as a physical correction requires an independent derivation.
    """
    k_eff_lead = N_W ** 2 + M_W ** 2    # = 74
    k_eff_nlo = M_W ** 2 + (M_W + 2) ** 2  # = 7² + 9² = 130
    ratio = k_eff_nlo / k_eff_lead
    delta_r = -C_NLO * UM_R_LEAD * (ratio - 1.0) / K_CS
    r_corrected = UM_R_LEAD + delta_r
    return {
        "k_eff_lead": k_eff_lead,
        "k_eff_nlo": k_eff_nlo,
        "ratio": ratio,
        "c_nlo": C_NLO,
        "delta_r": delta_r,
        "r_nlo_corrected": r_corrected,
        "fractional_correction": abs(delta_r) / UM_R_LEAD,
        "verdict": "ABOVE_SCENARIO_TARGET" if r_corrected > R_SCENARIO_TARGET else "AT_OR_BELOW_SCENARIO_TARGET",
        "note": (
            "Arithmetic from the declared correction model, compared with an "
            "assumed target; neither an ACT bound nor a physical proof."
        ),
    }


def nonminimal_kk_coupling_correction(xi: float = 1.0 / 6.0) -> Dict[str, object]:
    """Evaluate the historical non-minimal coupling correction formula.

    A non-minimal curvature coupling ξ·R·Φ² in the inflaton action shifts
    the slow-roll parameters.  For the conformal coupling limit ξ = 1/6
    (the maximum physically motivated value before fine-tuning):

        Δr_ξ = −12 ξ · r_lead / (1 + 6 ξ · φ₀_eff²)

    Parameters
    ----------
    xi : float
        Non-negative scenario input. This function does not establish a
        physical range, normalization, or observational interpretation.
    """
    if xi < 0.0:
        raise ValueError("xi must be non-negative")
    phi0_eff = N_W * 2.0 * math.pi * PHI0
    denominator = 1.0 + 6.0 * xi * phi0_eff ** 2
    delta_r = -12.0 * xi * UM_R_LEAD / denominator
    r_corrected = UM_R_LEAD + delta_r
    return {
        "xi": xi,
        "phi0_eff": phi0_eff,
        "denominator": denominator,
        "delta_r": delta_r,
        "r_xi_corrected": r_corrected,
        "fractional_correction": abs(delta_r) / UM_R_LEAD,
        "verdict": "ABOVE_SCENARIO_TARGET" if r_corrected > R_SCENARIO_TARGET else "AT_OR_BELOW_SCENARIO_TARGET",
        "note": (
            "Arithmetic from the declared coupling model, compared with an "
            "assumed target; its physical derivation is not established here."
        ),
    }


def combined_minimum_r() -> Dict[str, object]:
    """Evaluate the two declared correction terms at their specified inputs."""
    nlo = nlo_braid_correction()
    xi_corr = nonminimal_kk_coupling_correction(xi=1.0 / 6.0)
    r_min = UM_R_LEAD + float(nlo["delta_r"]) + float(xi_corr["delta_r"])
    above_target = r_min > R_SCENARIO_TARGET
    return {
        "r_lead": UM_R_LEAD,
        "delta_r_nlo": nlo["delta_r"],
        "delta_r_xi_max": xi_corr["delta_r"],
        "r_minimum_5d_eft": r_min,
        "act_dr6_upper_95": None,
        "r_scenario_target": R_SCENARIO_TARGET,
        "tension_irreducible_in_5d_eft": None,
        "gap_to_scenario_target": r_min - R_SCENARIO_TARGET,
        "verdict": "ABOVE_SCENARIO_TARGET" if above_target else "AT_OR_BELOW_SCENARIO_TARGET",
        "certificate": (
            "This calculation evaluates two declared terms for a hypothetical "
            "target. It does not certify a minimum over all 5D-EFT corrections "
            "or establish an observational tension."
        ),
    }


def act_dr6_tension_verdict() -> Dict[str, object]:
    """Return the source-qualified status and conditional correction calculations."""
    nlo = nlo_braid_correction()
    xi_corr = nonminimal_kk_coupling_correction()
    minimum = combined_minimum_r()
    return {
        "um_r_leading": UM_R_LEAD,
        "act_dr6_upper_95": None,
        "r_scenario_target": R_SCENARIO_TARGET,
        "tension_sigma_above_limit": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "p2_falsifier_triggered": None,
        "nlo_correction": nlo,
        "xi_correction": xi_corr,
        "minimum_achievable_r": minimum,
        "conclusion": (
            "The nominal r and corrections are implementation inputs and outputs. "
            "The ACT 0.016 citation is unrelated; the physical derivation, pivot, "
            "and likelihood must be reconciled before any observational verdict."
        ),
    }


def cmbs4_preregistered_routing(
    r_measured: float,
    sigma: float,
    detection_sigma: float = 0.0,
) -> Dict[str, object]:
    """Record supplied scenario inputs without issuing an empirical verdict.

    A detection significance is not a significance of exclusion relative to
    the model. The historical thresholds are retained for traceability, but
    a matched pivot, likelihood and preregistered decision rule are required.
    """
    if not all(math.isfinite(value) for value in (r_measured, sigma, detection_sigma)):
        raise ValueError("scenario inputs must be finite")
    if sigma <= 0.0 or detection_sigma < 0.0:
        raise ValueError("sigma must be positive and detection_sigma non-negative")

    return {
        "r_measured": r_measured,
        "sigma": sigma,
        "detection_sigma": detection_sigma,
        "is_upper_limit": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "detail": (
            "Scenario input only: detection significance does not establish "
            "model exclusion; a matched pivot and likelihood are required."
        ),
        "p2_falsifier_triggered": None,
        "preregistration_version": "v11.9 (historical; not verified)",
        "consistent_threshold": CMBS4_CONSISTENT_THRESHOLD,
        "falsified_threshold": CMBS4_FALSIFIED_THRESHOLD,
        "docs_to_update": [
            "3-FALSIFICATION/OBSERVATION_TRACKER.md",
            "docs/CLAIM_MASTER_BOARD.md",
            "FALLIBILITY.md",
            "docs/WAVE_CHANGELOG.md",
            "STATUS.md",
        ],
    }


def deep_analysis_report() -> Dict[str, object]:
    """Full Pillar 292 deep analysis report."""
    tension = act_dr6_tension_verdict()
    minimum = combined_minimum_r()
    routing_consistent = cmbs4_preregistered_routing(
        r_measured=0.030, sigma=0.005, detection_sigma=3.0
    )
    routing_falsified = cmbs4_preregistered_routing(
        r_measured=0.006, sigma=0.002, detection_sigma=4.0
    )
    routing_tension = cmbs4_preregistered_routing(
        r_measured=0.012, sigma=0.004, detection_sigma=0.0
    )
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "separation_guard": separation_guard(),
        "tension_verdict": tension,
        "minimum_achievable_r": minimum,
        "cmbs4_preregistration": {
            "example_consistent": routing_consistent,
            "example_falsified": routing_falsified,
            "example_tension": routing_tension,
            "status": "HISTORICAL_SCENARIOS_NOT_VERIFIED_PREREGISTRATION",
            "decision_opportunity": "CMB-S4 (future)",
        },
        "summary": (
            "OBSERVATIONAL_COMPARISON_UNVERIFIED. The 0.016 target and "
            "correction formulas are conditional scenario inputs; neither a "
            "physical architecture limit nor an ACT tension is established."
        ),
    }
