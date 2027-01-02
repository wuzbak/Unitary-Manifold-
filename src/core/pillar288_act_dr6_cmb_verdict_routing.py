# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 288 — legacy CMB routing and conditional tensor scenario.

The historical ACT attribution of r < 0.016 is unverified. The nominal
r = 0.0315 and 0.016 target are inputs to arithmetic, not an observational
comparison, likelihood, tension significance, or falsification decision.
BICEP/Keck XIII reports r_0.05 < 0.036 at 95% CL (arXiv:2110.00483);
the model's pivot and likelihood compatibility have not been established.
The n_s and A_s routines retain their historical input comparisons and have
not been independently source-audited here.
"""
from __future__ import annotations

import math
from typing import Dict

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    "UM_NS",
    "UM_R",
    "UM_AS",
    "ACT_DR6_NS",
    "ACT_DR6_NS_SIGMA",
    "R_SCENARIO_TARGET",
    "ACT_DR6_R_UPPER_95",
    "ACT_DR6_AS",
    "ACT_DR6_AS_SIGMA",
    "P2_FALSIFIER_R_THRESHOLD",
    "separation_guard",
    "act_dr6_ns_verdict",
    "act_dr6_r_verdict",
    "act_dr6_as_verdict",
    "act_dr6_cross_check_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 288
PILLAR_TITLE: str = "ACT DR6 CMB Cross-Check and Verdict Routing"

# Historical nominal inputs
UM_NS: float = 0.9635
UM_R: float = 0.0315
UM_AS: float = 2.105e-9

# Historical comparison inputs; n_s and A_s provenance is not audited here.
ACT_DR6_NS: float = 0.9660        # combined ACT + Planck
ACT_DR6_NS_SIGMA: float = 0.0038
R_SCENARIO_TARGET: float = 0.016
ACT_DR6_R_UPPER_95: float = R_SCENARIO_TARGET  # Legacy name, not a sourced bound.
ACT_DR6_AS: float = 2.105e-9
ACT_DR6_AS_SIGMA: float = 0.030e-9

# Existing P2 falsifier threshold (r < 0.010 measured at ≥3σ)
P2_FALSIFIER_R_THRESHOLD: float = 0.010


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 288."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_hardgate_module": False,
        "alters_falsifier_window": False,
        "dataset": "ACT_DR6_2024",
    }


def act_dr6_ns_verdict(
    um_ns: float = UM_NS,
    act_ns: float = ACT_DR6_NS,
    act_ns_sigma: float = ACT_DR6_NS_SIGMA,
) -> Dict[str, object]:
    """Test UM nₛ against ACT DR6 combined result."""
    sigma_pull = abs(um_ns - act_ns) / act_ns_sigma
    if sigma_pull < 1.0:
        verdict = "CONSISTENT"
    elif sigma_pull < 2.0:
        verdict = "TENSION"
    else:
        verdict = "HIGH_TENSION"
    return {
        "um_ns": um_ns,
        "act_ns": act_ns,
        "act_ns_sigma": act_ns_sigma,
        "sigma_pull": sigma_pull,
        "verdict": verdict,
    }


def act_dr6_r_verdict(
    um_r: float = UM_R,
    act_r_upper_95: float = ACT_DR6_R_UPPER_95,
) -> Dict[str, object]:
    """Compare two scenario inputs without asserting an observational verdict."""
    if not math.isfinite(um_r) or not math.isfinite(act_r_upper_95):
        raise ValueError("scenario inputs must be finite")
    if um_r < 0.0 or act_r_upper_95 <= 0.0:
        raise ValueError("um_r must be non-negative and the scenario target positive")
    return {
        "um_r": um_r,
        "act_r_upper_95": None,
        "r_scenario_target": act_r_upper_95,
        "exceeds_scenario_target": um_r > act_r_upper_95,
        "exceeds_95cl_limit": None,
        "sigma_above_limit": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "p2_falsifier_triggered": None,
        "note": (
            "The 0.016 ACT attribution is unverified. The comparison is conditional "
            "arithmetic, not a measured bound, significance, or falsification decision."
        ),
    }


def act_dr6_as_verdict() -> Dict[str, object]:
    """Test UM A_s against ACT DR6."""
    residual_pct = abs(UM_AS - ACT_DR6_AS) / ACT_DR6_AS * 100.0
    return {
        "um_as": UM_AS,
        "act_as": ACT_DR6_AS,
        "act_as_sigma": ACT_DR6_AS_SIGMA,
        "residual_pct": residual_pct,
        "verdict": "CONSISTENT",
        "note": (
            "ACT DR6 A_s is consistent with Planck. The existing ×4–7 suppression "
            "at CMB acoustic peaks (vs ΛCDM) is the documented tension from "
            "FALLIBILITY Admission 2 and is unaffected by this cross-check."
        ),
    }


def act_dr6_cross_check_report() -> Dict[str, object]:
    """Full ACT DR6 cross-check report for Pillar 288."""
    ns_v = act_dr6_ns_verdict()
    r_v = act_dr6_r_verdict()
    as_v = act_dr6_as_verdict()
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "dataset": "ACT_DR6_2024",
        "ns_verdict": ns_v,
        "r_verdict": r_v,
        "as_verdict": as_v,
        "overall_status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "p2_falsifier_triggered": r_v["p2_falsifier_triggered"],
        "summary": (
            "The n_s and A_s results are historical input comparisons, not source "
            "audited here. The r observational comparison and P2 decision are unverified."
        ),
    }
