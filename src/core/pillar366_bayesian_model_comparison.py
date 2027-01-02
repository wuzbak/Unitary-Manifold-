# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""
src/core/pillar366_bayesian_model_comparison.py
===============================================
Pillar 366 — Conditional Gaussian Residual Audit

This module performs only a conditional Gaussian residual *kernel*
calculation.  It does not construct posterior probabilities, model evidence,
or a Bayes factor.  The ACT DR6 and BK XIII tensor values are excluded from
those calculations until a matched likelihood and normalized prior/model
evidence specification are independently audited.

════════════════════════════════════════════════════════════════════════════
MOTIVATION
════════════════════════════════════════════════════════════════════════════

Pillar 330's Occam value is retained as historical scenario metadata only.
It is not evidence for a model comparison.  This pillar computes only
explicit Gaussian residual kernels whose inputs are marked conditional.

════════════════════════════════════════════════════════════════════════════
METHODOLOGY
════════════════════════════════════════════════════════════════════════════

For each matched parameter i, the log-likelihood contribution is:

    ln L_i = −(x_i − μ_i)² / (2σ_i²)   [Gaussian approximation]

where x_i = measured value, μ_i = UM prediction, σ_i = combined uncertainty.

The historical unnormalized residual score is:

    Δ ln L_kernel = Σ_i [ln L_i(UM) − ln L_i(reference)]

No prior, normalized evidence integral, or matched likelihood is supplied,
so neither a posterior nor a Bayes factor is validly defined here.

════════════════════════════════════════════════════════════════════════════
RESULTS
════════════════════════════════════════════════════════════════════════════

ACT DR6 and BK XIII tensor rows are excluded.  Their upper bounds are not
converted into assumed means/sigmas, and no tension or observational verdict
is emitted for them.

*Theory: ThomasCory Walker-Pearson.*
*Code, tests, document engineering: GitHub Copilot (AI).*
"""
from __future__ import annotations
import math
from typing import Dict, List, Optional, Tuple

__all__ = [
    "PILLAR_NUMBER", "PILLAR_TITLE", "PILLAR_STATUS", "ADJACENCY_TRACK_LABEL",
    "OCCAM_FACTOR_NATS", "EXTERNAL_COMPARATOR_AUDIT",
    "PARAMETER_TABLE",
    "separation_guard",
    "gaussian_log_likelihood_ratio",
    "compute_all_tensions",
    "total_likelihood_penalty",
    "net_bayesian_advantage",
    "bayesian_model_comparison",
    "pillar366_summary",
]

PILLAR_NUMBER: int = 366
PILLAR_TITLE: str = "Conditional Gaussian Residual Audit (No Bayesian Evidence)"
PILLAR_STATUS: str = "CONDITIONAL_MATH_ONLY"
ADJACENCY_TRACK_LABEL: str = "HARDGATE_ADJACENT"

# Occam factor from Pillar 330 (parameter compression advantage)
OCCAM_FACTOR_NATS: float = 136.0

# External tensor comparators are recorded only as audit metadata.  No assumed
# central value or sigma is inferred from a published upper bound.
EXTERNAL_COMPARATOR_AUDIT: Dict[str, Dict[str, object]] = {
    "ACT DR6": {
        "r_limit": None,
        "comparability": "NOT_AUDITED",
        "reason": "The r<0.016 attribution and assumed mean/sigma are unsupported.",
    },
    "BK XIII": {
        "r_limit": 0.036,
        "comparability": "NOT_AUDITED",
        "reason": "Published upper limit; model pivot and likelihood matching are unaudited.",
    },
}

# Parameter table: (name, um_pred, measured, sigma_combined, lcdm_sigma)
# sigma_combined = sqrt(sigma_theory² + sigma_exp²)
# lcdm_sigma: σ of ΛCDM+SM fit (0 means perfect fit by construction)
PARAMETER_TABLE: List[Dict] = [
    {
        "name": "n_s",
        "um_pred": 0.9635, "measured": 0.9649, "sigma": 0.0050,
        "lcdm_sigma": 0.0,
        "status": "CONSISTENT",
    },
    {
        "name": "r (BICEP/Keck BK18)",
        "um_pred": 0.0315, "measured": None, "sigma": None,
        "lcdm_sigma": 0.0,
        "note": "BK XIII upper bound; pivot and likelihood matching are unaudited.",
        "status": "UNVERIFIED_UPPER_BOUND",
        "computation_status": "EXCLUDED_UPPER_BOUND",
    },
    {
        "name": "r (ACT DR6)",
        "um_pred": 0.0315, "measured": None, "sigma": None,
        "lcdm_sigma": 0.0,
        "note": "The historical ACT bound and assumed scenario mean/sigma are unsupported.",
        "status": "UNVERIFIED_SCENARIO",
        "computation_status": "EXCLUDED_UNAUDITED_OBSERVATION",
        "observational_status": "UNSUPPORTED_SCENARIO_VALUE",
    },
    {
        "name": "c_s",
        "um_pred": 12.0/37.0, "measured": 12.0/37.0, "sigma": 0.02,
        "lcdm_sigma": 0.0,
        "note": "UM predicts c_s; ΛCDM doesn't; neutral contribution",
        "status": "CONSISTENT",
    },
    {
        "name": "w0 (Planck+BAO)",
        "um_pred": -1.0, "measured": -1.03, "sigma": 0.04,
        "lcdm_sigma": 0.0,
        "status": "CONSISTENT",
    },
    {
        "name": "wa (DESI DR2 combined)",
        "um_pred": 0.0, "measured": -0.75, "sigma": 0.25,
        "lcdm_sigma": 0.0,
        "status": "HIGH_TENSION",
    },
    {
        "name": "sin(2beta) (updated)",
        "um_pred": 0.7194, "measured": 0.699, "sigma": 0.025,
        "lcdm_sigma": 0.0,
        "status": "CONSISTENT",
    },
    {
        "name": "N_eff (BBN/Planck)",
        "um_pred": 3.046, "measured": 2.990, "sigma": 0.17,
        "lcdm_sigma": 0.0,
        "status": "CONSISTENT",
    },
    {
        "name": "alpha_s (PDG 2025)",
        "um_pred": 0.1179, "measured": 0.1180, "sigma": 0.005,
        "lcdm_sigma": 0.0,
        "status": "CONSISTENT",
    },
    {
        "name": "beta_birefringence",
        "um_pred": None, "measured": None, "sigma": None,
        "lcdm_sigma": 0.0,
        "note": "The historical 0.302° model value lies in the registered falsification gap; prediction sources conflict.",
        "status": "PREDICTION_CONFLICT_UNRESOLVED",
        "computation_status": "EXCLUDED_CONFLICTING_PREDICTION",
        "observational_status": "NOT_ASSESSED",
    },
]


def separation_guard() -> str:
    return (
        "HARDGATE_ADJACENT: Pillar 366 computes conditional Gaussian kernels, "
        "not a model likelihood ratio or Bayesian evidence. "
        "No framework derivation coverage affected."
    )


def gaussian_log_likelihood_ratio(
    um_pred: float,
    measured: float,
    sigma: float,
    lcdm_sigma: float = 0.0,
) -> float:
    """Compute a conditional Gaussian *kernel* difference, not model evidence.

    Raises on invalid or unnormalized-comparator inputs.  This is deliberately
    not a posterior or Bayes-factor routine: normalization constants and both
    model priors/evidences are absent.
    """
    values = (um_pred, measured, sigma, lcdm_sigma)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
        raise TypeError("All Gaussian inputs must be real numbers")
    if not all(math.isfinite(float(v)) for v in values):
        raise ValueError("All Gaussian inputs must be finite")
    if sigma <= 0:
        raise ValueError("sigma must be positive")
    if lcdm_sigma != 0.0:
        raise ValueError(
            "A nonzero lcdm_sigma is not an audited normalized comparator likelihood"
        )
    tension_um = (measured - um_pred) / sigma
    return -0.5 * tension_um ** 2


def compute_all_tensions() -> List[Dict[str, object]]:
    """Compute tension and log-likelihood contribution for each parameter.

    Returns
    -------
    list of dict
    """
    results = []
    for param in PARAMETER_TABLE:
        excluded = param.get("computation_status") not in (None, "CONDITIONAL_COMPUTABLE")
        if excluded:
            tension = None
            delta_ln_l = None
        else:
            tension = abs(param["measured"] - param["um_pred"]) / param["sigma"]
            delta_ln_l = gaussian_log_likelihood_ratio(
                param["um_pred"], param["measured"], param["sigma"],
                param.get("lcdm_sigma", 0.0),
            )
        results.append({
            "name": param["name"],
            "um_pred": param["um_pred"],
            "measured": param["measured"],
            "sigma": param["sigma"],
            "tension_sigma": tension,
            "delta_ln_L": delta_ln_l,
            "status": param.get("status", "UNKNOWN") if excluded else "CONDITIONAL_SCENARIO_ONLY",
            "scenario_status": param.get("status", "UNKNOWN"),
            "computation_status": param.get(
                "computation_status", "CONDITIONAL_COMPUTABLE"
            ),
            "observational_status": param.get(
                "observational_status", "SCENARIO_OR_MODEL_INPUT"
            ),
        })
    return results


def total_likelihood_penalty() -> float:
    """Sum only explicitly computable conditional Gaussian kernels."""
    tensions = compute_all_tensions()
    return sum(
        t["delta_ln_L"] for t in tensions
        if isinstance(t["delta_ln_L"], (int, float))
    )


def net_bayesian_advantage() -> float:
    """Fail closed: no posterior or Bayes factor is established."""
    raise RuntimeError(
        "Bayesian model evidence is not established; normalized priors and "
        "model likelihood/evidence are missing."
    )


def bayesian_model_comparison() -> Dict[str, object]:
    """Return an honest conditional-computation audit."""
    tensions = compute_all_tensions()
    total_penalty = total_likelihood_penalty()
    excluded = [
        t for t in tensions
        if t["computation_status"] != "CONDITIONAL_COMPUTABLE"
    ]
    conditional_params = [
        t for t in tensions
        if t["computation_status"] == "CONDITIONAL_COMPUTABLE"
    ]

    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "status": PILLAR_STATUS,
        "track": ADJACENCY_TRACK_LABEL,
        "occam_factor_nats": None,
        "historical_occam_scenario_nats": OCCAM_FACTOR_NATS,
        "conditional_gaussian_penalty_nats": total_penalty,
        "independence_and_covariances": "NOT_AUDITED",
        "net_bayesian_advantage_nats": None,
        "um_preferred": None,
        "posterior_status": "NOT_COMPUTED",
        "bayes_factor_status": "NOT_COMPUTED",
        "model_evidence_status": "NOT_ESTABLISHED",
        "n_parameters": len(PARAMETER_TABLE),
        "n_conditional_computable": len(conditional_params),
        "n_excluded": len(excluded),
        "parameter_tensions": tensions,
        "external_comparator_audit": EXTERNAL_COMPARATOR_AUDIT,
        "verdict": (
            "CONDITIONAL MATHEMATICS ONLY: Gaussian kernel residuals are reported "
            "for explicitly specified inputs. No posterior, model evidence, "
            "Bayes factor, or UM-preference verdict is established."
        ),
        "honest_caveat": (
            "ACT DR6 and BK XIII tensor inputs require an audited likelihood, "
            "matched pivot, normalized prior/model evidence, and an independent "
            "uncertainty budget before observational status or model comparison "
            "claims can be made."
        ),
        "separation_guard": separation_guard(),
    }


def pillar366_summary() -> Dict[str, object]:
    """Summary for Pillar 366."""
    return bayesian_model_comparison()
