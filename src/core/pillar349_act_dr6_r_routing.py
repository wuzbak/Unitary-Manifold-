# SPDX-License-Identifier: LicenseRef-DefensivePublicCommons-1.0
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 349 — historical tensor-routing and finite-product scenarios.

The assumed 0.016 ACT bound, zero central value and 0.008 uncertainty are
not source-verified observations. The Gaussian expression is an illustrative
relative likelihood, not a posterior, p-value or empirical tension. The loop
product is a finite assumed series, not an all-orders physical calculation
or irreducibility proof. No observational verdict or claim update is issued.
"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    # Constants
    "R_BRAIDED_LO",
    "R_BRAIDED_NLO",
    "R_BRAIDED_NNLO",
    "R_ACT_DR6_LIMIT",
    "R_ACT_DR6_CENTRAL",
    "R_ACT_SIGMA",
    "DELTA_LOOP_NLO",
    "DELTA_LOOP_NNLO",
    "C_S",
    "RHO_WZW",
    # Functions
    "r_braided_loop_budget",
    "bayesian_posterior_r",
    "bayesian_tension_sigma",
    "so_routing",
    "cmbs4_routing",
    "litebird_routing",
    "r_routing_protocol",
    "act_dr6_certificate",
    "separation_guard",
]

# ── Module identity ─────────────────────────────────────────────────────────────

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 349
PILLAR_TITLE: str = "Historical tensor-routing and finite-product scenarios"

# ── Constants ───────────────────────────────────────────────────────────────────

C_S: float = 12.0 / 37.0            # braided sound speed
RHO_WZW: float = 70.0 / 74.0        # WZW kinetic mixing ρ = 2n₁n₂/k_CS

R_BRAIDED_LO: float = 0.0315        # tree-level braided r
DELTA_LOOP_NLO: float = (RHO_WZW / (4.0 * math.pi))**2
DELTA_LOOP_NNLO: float = DELTA_LOOP_NLO**2
R_BRAIDED_NLO: float = R_BRAIDED_LO * (1.0 - DELTA_LOOP_NLO)
R_BRAIDED_NNLO: float = R_BRAIDED_NLO * (1.0 - DELTA_LOOP_NNLO)

# Historical scenario aliases; none establishes an ACT observation.
R_ACT_DR6_LIMIT: float = 0.016
R_ACT_DR6_CENTRAL: float = 0.0
R_ACT_SIGMA: float = 0.008


# ── Loop Budget ─────────────────────────────────────────────────────────────────

def r_braided_loop_budget(
    r_lo: float = R_BRAIDED_LO,
    rho: float = RHO_WZW,
    n_loops: int = 5,
) -> Dict[str, Any]:
    """Evaluate the assumed finite product, not a physical loop bound.

    r^{(n)} = r_LO × ∏_{k=1}^{n} (1 − (ρ/4π)^{2k})

    Parameters
    ----------
    r_lo : float
        Tree-level r_braided.
    rho : float
        WZW kinetic mixing parameter ρ.
    n_loops : int
        Maximum loop order.

    Returns
    -------
    dict with: r_at_each_order, total_shift, convergence_ratio.
    """
    if not math.isfinite(r_lo) or r_lo <= 0:
        raise ValueError("r_lo must be finite and positive")
    if not math.isfinite(rho) or abs(rho) >= 4 * math.pi:
        raise ValueError("rho must be finite with absolute value below 4*pi")
    if isinstance(n_loops, bool) or not isinstance(n_loops, int) or n_loops < 0:
        raise ValueError("n_loops must be a non-negative integer")
    r_current = r_lo
    orders = [{"loop": 0, "delta": 0.0, "r": r_current}]
    for k in range(1, n_loops + 1):
        delta_k = (rho / (4.0 * math.pi))**(2 * k)
        r_current = r_current * (1.0 - delta_k)
        orders.append({
            "loop": k,
            "delta_k": delta_k,
            "r": r_current,
            "fractional_shift_from_LO": (r_current - r_lo) / r_lo,
        })

    convergence_ratio = orders[-1]["r"] / r_lo

    return {
        "r_lo": r_lo,
        "rho": rho,
        "loop_orders": orders,
        "r_nnlo": orders[2]["r"] if n_loops >= 2 else None,
        "r_3loop": orders[3]["r"] if n_loops >= 3 else None,
        "last_order_r": orders[-1]["r"],
        "r_converged": None,
        "convergence_ratio": convergence_ratio,
        "series_type": "ASSUMED_FINITE_PRODUCT",
        "r_min_possible": None,
        "below_act_limit": None,
        "irreducible": None,
        "scenario_below_target": orders[-1]["r"] < R_ACT_DR6_LIMIT,
        "verdict": "Finite scenario only; no observational bound or all-orders claim is established.",
    }


# ── Bayesian Posterior ───────────────────────────────────────────────────────────

def bayesian_posterior_r(
    r_um: float = R_BRAIDED_NLO,
    r_act_central: float = R_ACT_DR6_CENTRAL,
    sigma_act: float = R_ACT_SIGMA,
) -> Dict[str, Any]:
    """Evaluate an assumed Gaussian shape without claiming posterior evidence."""
    if not math.isfinite(r_um) or not math.isfinite(r_act_central):
        raise ValueError("scenario values must be finite")
    if not math.isfinite(sigma_act) or sigma_act <= 0:
        raise ValueError("sigma_act must be finite and positive")
    z = (r_um - r_act_central) / sigma_act
    if not math.isfinite(z):
        raise ValueError("scenario offset is not finite")
    log_relative_likelihood = -0.5 * z * z

    return {
        "r_um": r_um,
        "scenario_central": r_act_central,
        "scenario_sigma": sigma_act,
        "scenario_z_score": z,
        "log_relative_likelihood": log_relative_likelihood,
        "relative_likelihood": math.exp(log_relative_likelihood),
        "r_act_central": None,
        "sigma_act": None,
        "z_score": None,
        "gaussian_sigma_tension": None,
        "log_posterior": None,
        "posterior_weight": None,
        "log_bayes_factor_vs_null": None,
        "bayes_factor_vs_null": None,
        "scope": "ASSUMED_GAUSSIAN_SCENARIO_ONLY",
        "interpretation": "Relative likelihood under assumed values; no observational posterior or tension is established.",
    }


# ── Tension Sigma ────────────────────────────────────────────────────────────────

def bayesian_tension_sigma(
    r_um: float = R_BRAIDED_NLO,
    r_act_limit: float = R_ACT_DR6_LIMIT,
    sigma_act: float = R_ACT_SIGMA,
) -> None:
    """Withhold observational significance; an upper limit is not a likelihood."""
    if not math.isfinite(r_um) or not math.isfinite(r_act_limit):
        raise ValueError("scenario values must be finite")
    if not math.isfinite(sigma_act) or sigma_act <= 0:
        raise ValueError("sigma_act must be finite and positive")
    return None


# ── Observatory Routing ──────────────────────────────────────────────────────────

def _unverified_tensor_routing(
    instrument: str, value_name: str, value: Optional[float],
    sigma_name: str, sigma: float,
) -> Dict[str, Any]:
    if value is not None and not math.isfinite(value):
        raise ValueError(f"{value_name} must be finite")
    if not math.isfinite(sigma) or sigma <= 0:
        raise ValueError(f"{sigma_name} must be finite and positive")
    return {
        "instrument": instrument,
        value_name: value,
        sigma_name: sigma,
        "r_um_prediction": R_BRAIDED_NLO,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "tension_sigma": None,
        "preregistered": None,
        "action": "Verify the likelihood, pivot, model and uncertainty before any claim update.",
    }


def so_routing(r_so: Optional[float] = None, sigma_r_so: float = 0.003) -> Dict[str, Any]:
    """Withhold an SO tensor verdict pending independent comparison."""
    return _unverified_tensor_routing("Simons Observatory Year 5", "r_so", r_so, "sigma_r_so", sigma_r_so)


def cmbs4_routing(r_s4: Optional[float] = None, sigma_r_s4: float = 0.001) -> Dict[str, Any]:
    """Withhold a CMB-S4 tensor verdict pending independent comparison."""
    return _unverified_tensor_routing("CMB-S4", "r_s4", r_s4, "sigma_r_s4", sigma_r_s4)


def litebird_routing(r_lb: Optional[float] = None, sigma_r_lb: float = 0.002) -> Dict[str, Any]:
    """Withhold tensor and joint verdicts; no birefringence input is supplied."""
    result = _unverified_tensor_routing("LiteBIRD", "r_lb", r_lb, "sigma_r_lb", sigma_r_lb)
    result["joint_protocol"] = {
        "beta_status": "NOT_ASSESSED",
        "primary_falsifier": (
            "β outside [0.22°, 0.38°] or in the predicted gap [0.29°, 0.31°] "
            "falsifies the braided-winding mechanism."
        ),
    }
    return result


# ── Master Routing Protocol ──────────────────────────────────────────────────────

def r_routing_protocol() -> Dict[str, Any]:
    """Return historical scenario calculations and blocked tensor routes."""
    loop_budget = r_braided_loop_budget()
    posterior = bayesian_posterior_r()
    tension = bayesian_tension_sigma()

    return {
        "current_status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "r_um_lo": R_BRAIDED_LO,
        "r_um_nlo": R_BRAIDED_NLO,
        "r_um_nnlo": R_BRAIDED_NNLO,
        "r_act_dr6_limit": None,
        "historical_scenario_target": R_ACT_DR6_LIMIT,
        "current_tension_sigma": tension,
        "loop_budget": loop_budget,
        "bayesian_posterior": posterior,
        "irreducible_certified": None,
        "routing_schedule": {
            "SO_Year5_2028": "Historical scenario only; no verified forecast.",
            "CMB-S4_2030": "Historical scenario only; no verified forecast.",
            "LiteBIRD_2032": "Tensor comparison unverified; birefringence not assessed here.",
        },
        "so_template": so_routing(),
        "cmbs4_template": cmbs4_routing(),
        "litebird_template": litebird_routing(),
        "p303_connection": (
            "Pillar 303 records unresolved assumptions in the loop scenario. "
            "This finite product does not establish a physical all-orders bound."
        ),
    }


# ── ACT DR6 Certificate ──────────────────────────────────────────────────────────

def act_dr6_certificate() -> Dict[str, Any]:
    """Return an explicit non-certificate pending source and theory review."""
    return {
        "certificate_id": None,
        "pillar": PILLAR_NUMBER,
        "r_um_nlo": R_BRAIDED_NLO,
        "r_um_nnlo": R_BRAIDED_NNLO,
        "r_act_dr6": None,
        "tension_sigma": None,
        "irreducible_at_all_loops": None,
        "bayesian_posterior": None,
        "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "falsification_condition": "Requires a verified likelihood and matched model comparison.",
        "routing_hash": None,
    }


# ── Separation guard ────────────────────────────────────────────────────────────

def separation_guard() -> str:
    """Confirm this is an adjacent-track rigor module."""
    return (
        "SEPARATION_INTACT: Pillar 349 contains historical scenario calculations. "
        "No observational tension, posterior or all-orders certificate is established."
    )
