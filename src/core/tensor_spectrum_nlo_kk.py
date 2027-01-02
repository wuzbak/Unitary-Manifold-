# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
# SPDX-License-Identifier: LicenseRef-DefensivePublicCommons-1.0
"""Pillar 529 — conditional tensor KK-mixing scenario.

The expression -2(n_w/k_cs)² is an assumed numerical correction, not an
independently verified physical NLO derivation or an all-orders limit. The
previous ACT 0.016 attribution and derived significance are unsupported.
"""
from __future__ import annotations

import math
from typing import Dict, Optional

__all__ = [
    "PILLAR_NUMBER", "PILLAR_STATUS", "PILLAR_TITLE", "K_CS", "N_W", "PI_KR",
    "R_LO", "DELTA_KK_GRAV", "R_NLO", "ACT_UPPER_LIMIT",
    "delta_kk_graviton_mixing", "r_nlo", "act_tension_verdict", "pillar529_report",
]

PILLAR_NUMBER: int = 529
PILLAR_STATUS: str = "CONDITIONAL_TENSOR_SCENARIO_ONLY"
PILLAR_TITLE: str = "Conditional Tensor Spectrum KK-Mixing Scenario"
K_CS: int = 74
N_W: int = 5
PI_KR: float = 37.0
R_LO: float = 0.0315
ACT_UPPER_LIMIT: None = None


def delta_kk_graviton_mixing(n_w: int = N_W, k_cs: int = K_CS) -> float:
    """Evaluate the assumed fractional correction -2(n_w/k_cs)²."""
    if any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in (n_w, k_cs)):
        raise ValueError("n_w and k_cs must be positive integers")
    return -2.0 * (n_w / k_cs) ** 2


DELTA_KK_GRAV: float = delta_kk_graviton_mixing()
R_NLO: float = R_LO * (1.0 + DELTA_KK_GRAV)


def r_nlo(r_lo: float = R_LO, n_w: int = N_W, k_cs: int = K_CS) -> float:
    """Return the conditional corrected tensor scenario."""
    if isinstance(r_lo, bool) or not isinstance(r_lo, (int, float)) or not math.isfinite(r_lo) or r_lo < 0:
        raise ValueError("r_lo must be a finite nonnegative scenario value")
    delta = delta_kk_graviton_mixing(n_w, k_cs)
    if delta < -1:
        raise ValueError("the assumed correction would produce a negative tensor ratio")
    return r_lo * (1.0 + delta)


def act_tension_verdict(r: Optional[float] = None) -> Dict[str, object]:
    """Withhold an ACT verdict until source and likelihood are verified."""
    if r is None:
        r = R_NLO
    if isinstance(r, bool) or not isinstance(r, (int, float)) or not math.isfinite(r) or r < 0:
        raise ValueError("r must be a finite nonnegative scenario value")
    return {
        "r": round(r, 6),
        "act_upper_limit": None,
        "passes_act": None,
        "tension_sigma": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "architecture_limit_unchanged": None,
    }


def pillar529_report() -> Dict[str, object]:
    """Return the conditional scenario and withheld observational verdict."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "status": PILLAR_STATUS,
        "derivation": {
            "scope": "ASSUMED_NUMERICAL_SCENARIO_NOT_PHYSICAL_NLO_PROOF",
            "r_lo": round(R_LO, 6),
            "delta_kk_grav": round(DELTA_KK_GRAV, 6),
            "r_nlo": round(R_NLO, 6),
            "correction_pct": round(DELTA_KK_GRAV * 100, 4),
        },
        "act_tension": act_tension_verdict(),
        "architecture_verdict": None,
        "summary": (
            f"r^{{NLO}} = {R_NLO:.4f} (LO = {R_LO:.4f}, "
            f"δ_KK = {DELTA_KK_GRAV*100:.3f}%). "
            "Historical scenario arithmetic only; ACT comparison and architecture "
            "limit are not established."
        ),
    }
