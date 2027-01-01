# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""
src/core/pillar368_so_dr1_joint_verdict.py
==========================================
Pillar 368 — SO DR1 + ACT DR6 + SPT-3G numerical scenario routing.

════════════════════════════════════════════════════════════════════════════
STATUS: ROUTING_INFRASTRUCTURE (non-hardgate)
════════════════════════════════════════════════════════════════════════════

MOTIVATION
══════════
The previously attributed ACT DR6 r < 0.016 value is unsupported and is not an
observational limit or likelihood. The cited arXiv:2403.05702 is unrelated
and does not establish that ACT value. Prior conclusions about its tension,
irreducibility, and pivot-scale comparison are not established.

The SO sensitivity values below are historical scenario assumptions, not
verified forecasts. The model value r = 0.0315 is implementation output, not
empirical evidence.

This pillar provides conditional numerical scenarios only. It withholds
observational tensor verdicts and claim updates pending independent
verification of likelihood, matched pivot, model comparison, and uncertainty.

KEY RESULTS
═══════════
- r/sigma ratios are conditional arithmetic, not a detection forecast
- The historical r=0.010 threshold is a scenario threshold, not a verdict
- BK XIII r=0.036 is a comparator with unaudited pivot/likelihood matching

ROUTING CUTS AND FALSIFIER BOUNDARY
═══════════════════════════════════
The numerical cut values below are preserved only for scenario classification;
they do not issue an observational verdict or authorize claim updates. The
LiteBIRD birefringence falsifier is unchanged: beta outside [0.22°, 0.38°] or
in [0.29°, 0.31°] falsifies braided winding. This module selects no beta pair.

*Theory: ThomasCory Walker-Pearson.*
*Code, tests, document engineering: GitHub Copilot (AI).*
"""
from __future__ import annotations
import math
from typing import Dict, List, Tuple

__all__ = [
    "PILLAR_NUMBER", "PILLAR_TITLE", "PILLAR_STATUS", "ADJACENCY_TRACK_LABEL",
    "R_UM_PREDICTION", "N_S_UM_PREDICTION",
    "SO_DR1_SIGMA_R", "SO_FIVEYEAR_SIGMA_R",
    "ACT_DR6_R_UPPER_BOUND", "ACT_DR6_SIGMA_R",
    "ACT_DR6_HISTORICAL_SCENARIO_VALUE", "ACT_DR6_HISTORICAL_SCENARIO_SIGMA",
    "SPT3G_R_UPPER_BOUND",
    "SPT3G_HISTORICAL_SCENARIO_VALUE",
    "FALSIFICATION_R_THRESHOLD",
    "separation_guard",
    "so_dr1_joint_routing",
    "joint_posterior_r",
    "instrument_sensitivity_table",
    "detection_significance",
    "so_preregistration_checklist",
    "pillar368_summary",
]

PILLAR_NUMBER: int = 368
PILLAR_TITLE: str = (
    "Simons Observatory DR1 + ACT DR6 + SPT-3G Numerical r-Scenario Routing"
)
PILLAR_STATUS: str = "ROUTING_INFRASTRUCTURE"
ADJACENCY_TRACK_LABEL: str = "HARDGATE_ADJACENT"

# Historical model outputs; neither value constitutes observational evidence.
R_UM_PREDICTION: float = 0.0315    # braided tensor-to-scalar ratio
N_S_UM_PREDICTION: float = 0.9635  # CMB spectral index

# Historical sensitivity assumptions, not verified forecasts.
SO_DR1_SIGMA_R: float = 0.006      # Simons Observatory DR1 (1σ)
SO_FIVEYEAR_SIGMA_R: float = 0.003  # Simons Observatory 5-year (1σ)

# Unsupported historical scenario inputs, not observational bounds.
ACT_DR6_HISTORICAL_SCENARIO_VALUE: float = 0.016
ACT_DR6_HISTORICAL_SCENARIO_SIGMA: float = 0.008
SPT3G_HISTORICAL_SCENARIO_VALUE: float = 0.036
# Legacy names retained for compatibility; these are not verified limits.
ACT_DR6_R_UPPER_BOUND: float = ACT_DR6_HISTORICAL_SCENARIO_VALUE
ACT_DR6_SIGMA_R: float = ACT_DR6_HISTORICAL_SCENARIO_SIGMA
SPT3G_R_UPPER_BOUND: float = SPT3G_HISTORICAL_SCENARIO_VALUE

# Historical scenario threshold; not sufficient to establish falsification.
FALSIFICATION_R_THRESHOLD: float = 0.010  # historical scenario threshold only


def separation_guard() -> str:
    return (
        "HARDGATE_ADJACENT: Pillar 368 provides numerical tensor scenario "
        "routing only. ACT DR6 and comparator inputs are unverified; observational "
        "verdicts and claim updates are withheld pending likelihood, pivot, "
        "model, and uncertainty verification."
    )


def _finite_real(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number")
    try:
        result = float(value)
    except (OverflowError, TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a finite real number") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be a finite real number")
    return result


def detection_significance(r_meas: float, sigma_r: float) -> float:
    """Return the signed r/sigma ratio for a numerical scenario.

    This is not an empirical detection significance without a validated
    likelihood and uncertainty model.
    """
    r_meas = _finite_real(r_meas, "r_meas")
    sigma_r = _finite_real(sigma_r, "sigma_r")
    if sigma_r <= 0.0:
        raise ValueError("sigma_r must be positive")
    ratio = r_meas / sigma_r
    if not math.isfinite(ratio):
        raise ValueError("scenario ratio is not finite")
    return ratio


def _tension_from_um(r_meas: float, sigma_r: float) -> float:
    """Return a model-offset ratio for scenario values, not empirical tension."""
    result = abs(r_meas - R_UM_PREDICTION) / sigma_r
    if not math.isfinite(result):
        raise ValueError("scenario offset ratio is not finite")
    return result


def so_dr1_joint_routing(
    r_meas: float,
    sigma_r: float,
    instrument: str = "SO_DR1",
) -> Dict[str, object]:
    """Classify a supplied numerical scenario without an observational verdict.

    Parameters
    ----------
    r_meas : float
        Scenario central value. Negative estimates are allowed.
    sigma_r : float
        Positive scenario uncertainty (1σ).
    instrument : str
        Non-empty instrument label; provenance is not verified here.

    Returns
    -------
    dict
        Scenario-only arithmetic and an explicit withheld-verdict state.
    """
    r_meas = _finite_real(r_meas, "r_meas")
    sigma_r = _finite_real(sigma_r, "sigma_r")
    if sigma_r <= 0.0:
        raise ValueError("sigma_r must be positive")
    if not isinstance(instrument, str) or not instrument.strip():
        raise ValueError("instrument must be a non-empty string")

    detection_sig = detection_significance(r_meas, sigma_r)
    um_tension = _tension_from_um(r_meas, sigma_r)
    upper_3sigma = r_meas + 3.0 * sigma_r
    lower_3sigma = r_meas - 3.0 * sigma_r
    if not math.isfinite(upper_3sigma) or not math.isfinite(lower_3sigma):
        raise ValueError("scenario interval is outside the representable numeric range")

    if r_meas >= 0.020 and detection_sig >= 3.0 and um_tension <= 1.0:
        scenario_classification = "UM_PREDICTION_COMPATIBLE_SCENARIO"
    elif r_meas >= 0.020 and detection_sig >= 3.0:
        scenario_classification = "POSITIVE_R_DETECTION_SCENARIO"
    elif r_meas < FALSIFICATION_R_THRESHOLD and upper_3sigma < FALSIFICATION_R_THRESHOLD:
        scenario_classification = "LOW_R_SCENARIO_BELOW_THRESHOLD_AT_3SIGMA"
    elif r_meas < FALSIFICATION_R_THRESHOLD:
        scenario_classification = "LOW_R_SCENARIO_NOT_SEPARATED_AT_3SIGMA"
    elif um_tension >= 2.5:
        scenario_classification = "HIGH_OFFSET_SCENARIO"
    else:
        scenario_classification = "OTHER_NUMERICAL_SCENARIO"

    return {
        "pillar": PILLAR_NUMBER,
        "instrument": instrument.strip(),
        "scenario_r_value": r_meas,
        "scenario_sigma_r": sigma_r,
        "model_r_scenario_value": R_UM_PREDICTION,
        "scenario_r_over_sigma": round(detection_sig, 2),
        "scenario_offset_from_model_sigma": round(um_tension, 2),
        "three_sigma_interval": [lower_3sigma, upper_3sigma],
        "scenario_classification": scenario_classification,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "scope": "NUMERICAL_SCENARIO_ONLY",
        "description": (
            f"Scenario arithmetic for r={r_meas:.4f} ± {sigma_r:.4f}: "
            f"{scenario_classification}. The ratio uses only the supplied "
            "statistical uncertainty; model uncertainty and likelihood "
            "validation are not included. No observational verdict or claim "
            "update is authorized."
        ),
        "required_action": (
            "Verify the published likelihood, matched pivot, model comparison, "
            "and uncertainty budget before any observational verdict or claim update."
        ),
        "historical_scenario_threshold_r": FALSIFICATION_R_THRESHOLD,
    }


def joint_posterior_r(
    measurements: List[Tuple[float, float, float]],
) -> Dict[str, object]:
    """Combine explicit independent Gaussian scenarios (inverse-variance toy model).

    Parameters
    ----------
    measurements : list of (r_central, sigma_r, weight)
        List of (central value, positive sigma, positive relative weight) triples.
        Independence and Gaussian likelihoods are assumptions, not verified
        properties of the cited instruments.

    Returns
    -------
    dict
        Scenario combination only; no empirical posterior or verdict is claimed.
    """
    if not isinstance(measurements, (list, tuple)):
        raise ValueError("measurements must be a list or tuple of triples")
    if not measurements:
        return {
            "scenario_r_combination": None,
            "scenario_sigma_combination": None,
            "scope": "INDEPENDENT_GAUSSIAN_SCENARIO_ONLY",
            "status": "NO_SCENARIO_INPUTS",
        }

    log_precisions = []
    values = []
    for index, measurement in enumerate(measurements):
        if not isinstance(measurement, (tuple, list)) or len(measurement) != 3:
            raise ValueError(f"measurement {index} must be an (r, sigma, weight) triple")
        r_c = _finite_real(measurement[0], f"measurement {index} r")
        sigma_r = _finite_real(measurement[1], f"measurement {index} sigma")
        weight = _finite_real(measurement[2], f"measurement {index} weight")
        if sigma_r <= 0.0:
            raise ValueError(f"measurement {index} sigma must be positive")
        if weight <= 0.0:
            raise ValueError(f"measurement {index} weight must be positive")
        values.append(r_c)
        log_precisions.append(math.log(weight) - 2.0 * math.log(sigma_r))

    max_log_precision = max(log_precisions)
    scaled_precisions = [math.exp(p - max_log_precision) for p in log_precisions]
    total_scaled_precision = math.fsum(scaled_precisions)
    normalized_weights = [p / total_scaled_precision for p in scaled_precisions]
    r_post = math.fsum(w * r for w, r in zip(normalized_weights, values))
    log_sigma_post = -0.5 * (max_log_precision + math.log(total_scaled_precision))
    try:
        sigma_post = math.exp(log_sigma_post)
    except OverflowError as exc:
        raise ValueError("combined scenario is outside the representable numeric range") from exc
    if not math.isfinite(r_post) or not math.isfinite(sigma_post) or sigma_post <= 0.0:
        raise ValueError("combined scenario is outside the representable numeric range")

    um_tension = abs(r_post - R_UM_PREDICTION) / sigma_post
    if not math.isfinite(um_tension):
        raise ValueError("combined scenario offset is outside the representable numeric range")

    return {
        "scenario_r_combination": r_post,
        "scenario_sigma_combination": sigma_post,
        "model_r_scenario_value": R_UM_PREDICTION,
        "scenario_offset_from_model_sigma": round(um_tension, 2),
        "n_measurements": len(measurements),
        "scope": "INDEPENDENT_GAUSSIAN_SCENARIO_ONLY",
        "assumptions": ["independent inputs", "Gaussian errors", "relative weights"],
        "observational_verdict": "WITHHELD_UNVERIFIED_LIKELIHOOD_AND_MODEL",
    }


def instrument_sensitivity_table() -> List[Dict[str, object]]:
    """Return historical instrument inputs and sensitivity scenarios.

    Returns
    -------
    list of dict
    """
    return [
        {
            "instrument": "BICEP/Keck BK XIII comparator",
            "type": "historical_comparator",
            "historical_comparator_value": 0.036,
            "status": "COMPARATOR ONLY — pivot and likelihood match unaudited",
            "year": "historical",
        },
        {
            "instrument": "SPT-3G 2022",
            "type": "historical_unverified_scenario",
            "historical_scenario_value": SPT3G_HISTORICAL_SCENARIO_VALUE,
            "status": "UNVERIFIED HISTORICAL VALUE — not treated as an observational limit",
            "year": "historical",
        },
        {
            "instrument": "ACT DR6",
            "type": "unverified_historical_scenario",
            "historical_scenario_value": ACT_DR6_HISTORICAL_SCENARIO_VALUE,
            "historical_assumed_sigma_r": ACT_DR6_HISTORICAL_SCENARIO_SIGMA,
            "status": "OBSERVATIONAL COMPARISON UNVERIFIED — not an upper limit or likelihood",
            "year": "historical",
        },
        {
            "instrument": "Simons Observatory DR1",
            "type": "historical_sensitivity_scenario",
            "historical_assumed_sigma_r": SO_DR1_SIGMA_R,
            "conditional_r_over_sigma_if_model_value_assumed": round(
                R_UM_PREDICTION / SO_DR1_SIGMA_R, 1
            ),
            "status": "HISTORICAL SENSITIVITY SCENARIO — not a verified forecast",
            "year": "~2027",
        },
        {
            "instrument": "Simons Observatory 5-year",
            "type": "historical_sensitivity_scenario",
            "historical_assumed_sigma_r": SO_FIVEYEAR_SIGMA_R,
            "conditional_r_over_sigma_if_model_value_assumed": round(
                R_UM_PREDICTION / SO_FIVEYEAR_SIGMA_R, 1
            ),
            "status": "HISTORICAL SENSITIVITY SCENARIO — not a verified forecast",
            "year": "~2029",
        },
        {
            "instrument": "CMB-S4",
            "type": "historical_sensitivity_scenario",
            "historical_assumed_sigma_r": 0.001,
            "conditional_r_over_sigma_if_model_value_assumed": round(
                R_UM_PREDICTION / 0.001, 1
            ),
            "status": "HISTORICAL SENSITIVITY SCENARIO — not a verified forecast",
            "year": "~2030",
        },
    ]


def so_preregistration_checklist() -> List[Dict[str, object]]:
    """Checklist of open prerequisites; entries do not establish observations.

    Returns
    -------
    list of dict
        Checklist items with status SCENARIO_ONLY or OPEN.
    """
    return [
        {
            "item": "SO-PR-1",
            "description": "Historical model value r=0.0315 retained as a scenario input",
            "status": "SCENARIO_ONLY — not empirical validation",
            "reference": "Pillar 368",
        },
        {
            "item": "SO-PR-2",
            "description": "Historical low-r scenario threshold retained without an observational verdict",
            "status": "OPEN — verify likelihood, pivot, model, and uncertainty first",
            "reference": "Pillar 368",
        },
        {
            "item": "SO-PR-3",
            "description": "Historical positive-r scenario threshold retained without confirmation",
            "status": "OPEN — verify likelihood, pivot, model, and uncertainty first",
            "reference": "Pillar 368",
        },
        {
            "item": "SO-PR-4",
            "description": "ACT DR6 historical scenario identified as unsupported pending source verification",
            "status": "OPEN — no observational comparison established",
            "reference": "Pillars 335, 357",
        },
        {
            "item": "SO-PR-5",
            "description": "Assess verified SO DR1 likelihood and assumptions before comparison",
            "status": "OPEN — awaiting data and independent audit",
            "reference": "Pillars 298, 335, 349, 357",
        },
    ]


def pillar368_summary() -> Dict[str, object]:
    """Summary dict for Pillar 368."""
    tbl = instrument_sensitivity_table()
    so_entry = next(t for t in tbl if "Simons Observatory DR1" in t["instrument"])
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "status": PILLAR_STATUS,
        "adjacency": ADJACENCY_TRACK_LABEL,
        "model_r_scenario_value": R_UM_PREDICTION,
        "so_dr1_conditional_r_over_sigma": so_entry[
            "conditional_r_over_sigma_if_model_value_assumed"
        ],
        "so_dr1_historical_assumed_sigma_r": SO_DR1_SIGMA_R,
        "act_dr6_status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "falsification_condition": (
            "r < 0.010 is a historical scenario threshold only; no P2 verdict without verified "
            "likelihood, pivot, model, and uncertainty."
        ),
        "confirmation_condition": (
            "Historical scenario threshold only; no P3 verdict without verified "
            "likelihood, pivot, model, and uncertainty."
        ),
        "litebird_beta_falsifier": (
            "beta outside [0.22°, 0.38°] or in [0.29°, 0.31°] falsifies braided winding."
        ),
        "preregistration_complete": False,
    }
