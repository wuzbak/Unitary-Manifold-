# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Pillar 1012 — 10D branch canonicality lift ((5,6) vs (5,7)).

Adjacent lane: historical branch arithmetic, not a certified physical
selection or a validated 10D lift. Nonintegral flux and parity are unassessed.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from src.core.pillar541_branch_canonicality_certificate import (
    BETA_CANONICAL_DEG,
    BETA_SHADOW_DEG,
    z2_odd_boundary_phase,
)
from src.core.pillar1011_tend_flux_selection_measure_audit import flux_selection_measure_audit
from src.eleventd.g4_flux_vacuum_link import CANDIDATES
from src.tend.flux_landscape import landscape_resolution_check

__all__ = [
    "PILLAR_NUMBER",
    "PILLAR_GATE",
    "PILLAR_STATUS",
    "PILLAR_VALID",
    "branch_projection_row",
    "branch_projection_table",
    "branch_canonicality_lift_report",
    "pillar1012_summary",
]

PILLAR_NUMBER: int = 1012
PILLAR_GATE: str = "TEN_D_BRANCH_CANONICALITY_LIFT"
PILLAR_STATUS: str = "TEN_D_BRANCH_LIFT_NOT_ESTABLISHED"

_PAIR_57: Tuple[int, int] = (5, 7)
_PAIR_56: Tuple[int, int] = (5, 6)


def branch_projection_row(n1: int, n2: int) -> Dict[str, Any]:
    """Return one branch row lifted into 10D compactification/selection fields."""
    if any(isinstance(n, bool) or not isinstance(n, int) or n <= 0 for n in (n1, n2)):
        raise ValueError("winding numbers must be positive integers")
    k_cs = n1 * n1 + n2 * n2
    n_flux = k_cs // 2 if k_cs % 2 == 0 else None
    z2 = z2_odd_boundary_phase(n1, n2) if n1 == 5 else None
    flux_resolution = landscape_resolution_check(n_flux=n_flux) if n_flux is not None else None
    candidate_in_uv_gate = n1 in CANDIDATES
    parity = z2["is_z2_odd"] if z2 is not None else None

    scenario_checks: List[str] = []
    if parity is None:
        scenario_checks.append("boundary_phase_not_assessed")
    elif parity is False:
        scenario_checks.append("assumed_boundary_product_is_even")
    if n_flux is None:
        scenario_checks.append("flux_count_nonintegral")
    elif n_flux != 37:
        scenario_checks.append("does_not_match_historical_flux_count_37")
    if not candidate_in_uv_gate:
        scenario_checks.append("not_in_uv_candidate_set_{5,7}")
    if candidate_in_uv_gate and n1 == 7:
        scenario_checks.append("historical_uv_selection_not_validated_for_n1_7")

    return {
        "pair": (n1, n2),
        "k_cs": k_cs,
        "n_flux": n_flux,
        "z2_odd_boundary_pass": parity,
        "is_uv_candidate": candidate_in_uv_gate,
        "flux_resolution_pass": bool(flux_resolution["pass"]) if flux_resolution is not None else None,
        "survives_uv_selection": None,
        "status": "PHYSICAL_SELECTION_NOT_ASSESSED",
        "scope": "HISTORICAL_ASSUMPTIONS_ONLY",
        "suppression_reasons": [],
        "scenario_checks": scenario_checks,
    }


def branch_projection_table() -> List[Dict[str, Any]]:
    """Return canonical-vs-shadow branch projection rows in fixed order."""
    return [
        branch_projection_row(*_PAIR_57),
        branch_projection_row(*_PAIR_56),
    ]


def branch_canonicality_lift_report() -> Dict[str, Any]:
    """Return full 10D lift report for canonical/shadow branch handling."""
    projection = branch_projection_table()
    measure = flux_selection_measure_audit()

    return {
        "pillar": PILLAR_NUMBER,
        "gate": PILLAR_GATE,
        "status": PILLAR_STATUS,
        "valid": None,
        "projection_table": projection,
        "selection_bridge": {
            "selected_n_w": None,
            "historical_selected_n_w": measure["selected_n_w"],
            "candidate_measure_table": measure["candidate_measure_table"],
            "scope": "HISTORICAL_UNVERIFIED_SELECTION",
        },
        "birefringence_discriminator": {
            "beta_57_deg": BETA_CANONICAL_DEG,
            "beta_56_deg": BETA_SHADOW_DEG,
            "gap_deg": BETA_CANONICAL_DEG - BETA_SHADOW_DEG,
            "scope": "HISTORICAL_BRANCH_ASSIGNMENTS_NOT_VERIFIED",
        },
        "open_assumptions": [
            "full_10d_moduli_dynamics_still_required_for_non_adjacent_promotion",
            "this_lift_is_epistemic_structure_not_new_physics_promotion",
        ],
        "interpretation": (
            "Both historical branch scenarios remain explicit. Neither physical "
            "selection nor a 10D lift is certified."
        ),
    }


PILLAR_VALID: None = None


def pillar1012_summary() -> Dict[str, Any]:
    """Return concise Pillar 1012 summary."""
    report = branch_canonicality_lift_report()
    return {
        "pillar": PILLAR_NUMBER,
        "title": "10D Branch Canonicality Lift",
        "gate": PILLAR_GATE,
        "status": PILLAR_STATUS,
        "valid": PILLAR_VALID,
        "selected_n_w": report["selection_bridge"]["selected_n_w"],
        "canonical_status": report["projection_table"][0]["status"],
        "shadow_status": report["projection_table"][1]["status"],
    }
