# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Pillar 632 — historical tensor sensitivity and loop scenarios.

The ACT 0.016 attribution is unsupported; the finite loop arithmetic is not
an all-orders irreducibility proof. Sensitivities, dates, and decision cuts
are historical assumptions, not verified forecasts or preregistration.
"""
from __future__ import annotations

from typing import Any, Dict, List

__all__ = [
    "PILLAR_NUMBER",
    "PILLAR_STATUS",
    "PILLAR_TITLE",
    "VERSION",
    "R_BRAIDED",
    "R_NLO",
    "LOOP_CORRECTION_PER_LOOP",
    "LOOPS_NEEDED_TO_REACH_ACT",
    "PERTURBATIVITY_BREAK_LOOPS",
    "ACT_R_UPPER_95CL",
    "BICEP_KECK_R_UPPER_95CL",
    "SIGMA_R_SO",
    "SIGMA_R_CMB_S4",
    "SO_DATE",
    "CMB_S4_DATE",
    "act_irreducibility_certificate",
    "cmb_s4_so_decision_protocol",
    "tension_trajectory",
    "what_is_claimed",
    "what_is_NOT_claimed",
    "pillar_report",
]

PILLAR_NUMBER: int = 632
PILLAR_STATUS: str = "OBSERVATIONAL_COMPARISON_UNVERIFIED"
PILLAR_TITLE: str = "Historical Tensor Loop and Sensitivity Scenarios"
VERSION: str = "v20.9"

R_BRAIDED: float = 0.0315
R_NLO: float = 0.03132          # historical scenario value
LOOP_CORRECTION_PER_LOOP: float = 0.0057   # assumed per-loop factor
LOOPS_NEEDED_TO_REACH_ACT: int = 87        # historical linear scenario
PERTURBATIVITY_BREAK_LOOPS: int = 176      # historical index, not a proven break

ACT_R_UPPER_95CL: None = None
BICEP_KECK_R_UPPER_95CL: float = 0.036  # BICEP/Keck 2022 95% CL

SIGMA_R_SO: float = 0.003    # Simons Observatory DR1 projected
SIGMA_R_CMB_S4: float = 0.001  # CMB-S4 projected
SO_DATE: str = "2028"
CMB_S4_DATE: str = "2030"


def act_irreducibility_certificate() -> Dict[str, Any]:
    """Return conditional finite-loop arithmetic, not a certificate."""
    scenario_value = R_NLO * (1.0 - LOOP_CORRECTION_PER_LOOP) ** PERTURBATIVITY_BREAK_LOOPS
    return {
        "r_braided": R_BRAIDED,
        "historical_r_nlo_scenario": R_NLO,
        "historical_per_loop_factor": LOOP_CORRECTION_PER_LOOP,
        "historical_linear_target_index": LOOPS_NEEDED_TO_REACH_ACT,
        "historical_index": PERTURBATIVITY_BREAK_LOOPS,
        "historical_geometric_value_at_index": scenario_value,
        "certificate_id": None,
        "verdict": PILLAR_STATUS,
        "architecture_limit": None,
        "status": "CONDITIONAL_SCENARIO_ONLY",
        "action": "Independently verify the physical derivation, convergence, observational source and likelihood.",
    }


def cmb_s4_so_decision_protocol() -> Dict[str, Any]:
    """Return historical scenario inputs without a preregistration claim."""
    return {
        "historical_so_date": SO_DATE,
        "historical_cmb_s4_date": CMB_S4_DATE,
        "historical_scenario_sigma_r_so": SIGMA_R_SO,
        "historical_scenario_sigma_r_cmb_s4": SIGMA_R_CMB_S4,
        "branches": {
            "A": {
                "condition": "r measured in [0.025, 0.040] at ≥2σ",
            },
            "B": {
                "condition": "r < 0.020 at ≥3σ",
            },
            "C": {
                "condition": "r < 0.016",
            },
        },
        "branch_scope": "HISTORICAL_SCENARIOS_ONLY",
        "observational_verdict": PILLAR_STATUS,
        "pre_registration_reference": None,
    }


def tension_trajectory() -> Dict[str, Any]:
    """Summarise the multi-experiment r-tension landscape."""
    return {
        "planck_2018": {"historical_scenario_upper": 0.064, "consistent_with_um": None},
        "bicep_keck_2022": {"r_upper": BICEP_KECK_R_UPPER_95CL, "consistent_with_um": None, "scope": "BK XIII; pivot and likelihood matching unaudited"},
        "act_dr6": {"r_upper": None, "consistent_with_um": None, "tension": None},
        "um_prediction": {"r": R_BRAIDED, "historical_r_nlo_scenario": R_NLO},
        "arbitration": None,
    }


def what_is_claimed() -> List[str]:
    """Return the list of honest claims."""
    return [
        "The historical finite-loop scenario is reproducible arithmetic under stated assumptions.",
        "The implementation returns a tensor scenario value near 0.0315.",
        "BK XIII reports an upper limit; model pivot and likelihood matching remain unaudited.",
        "Independent scientific review is required before any observational comparison.",
    ]


def what_is_NOT_claimed() -> List[str]:
    """Return the honest non-claims."""
    return [
        "The historical ACT 0.016 attribution is not established by its cited source.",
        "No all-orders irreducibility proof is established by the finite scenario.",
        "The local branch descriptions do not establish external preregistration.",
    ]


def pillar_report() -> Dict[str, Any]:
    """Return the full Pillar 632 report."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "status": PILLAR_STATUS,
        "version": VERSION,
        "adjacent_track": False,
        "act_irreducibility_certificate": act_irreducibility_certificate(),
        "cmb_s4_so_decision_protocol": cmb_s4_so_decision_protocol(),
        "tension_trajectory": tension_trajectory(),
        "what_is_claimed": what_is_claimed(),
        "what_is_NOT_claimed": what_is_NOT_claimed(),
        "toe_score_delta": 0.0,
        "hardgate_score_delta": 0.0,
    }
