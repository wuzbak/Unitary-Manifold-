# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 297 — historical CMB network routing (adjacent track).

The ACT r < 0.016 attribution and the claimed independent SPT-3G r < 0.036
bound have not been established by a source audit. BICEP/Keck XIII reports
r_0.05 < 0.036 at 95% CL (arXiv:2110.00483); compatibility with the model's
pivot and likelihood remains unaudited. The historical numerical routing
rules are not verified preregistration or an empirical falsification rule.
The n_s comparisons are retained as historical inputs, not audited here.
"""
from __future__ import annotations

import math
from typing import Dict, List

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    "UM_R_HARDGATED",
    "UM_NS_HARDGATED",
    "SPT3G_NS_ALONE",
    "SPT3G_NS_ALONE_SIGMA",
    "SPT3G_NS_PLANCK",
    "SPT3G_NS_PLANCK_SIGMA",
    "SPT3G_R_UPPER_95",
    "BICEP_KECK_R_UPPER_95",
    "ACT_DR6_R_UPPER_95",
    "P2_FALSIFIER_THRESHOLD",
    "JOINT_CONSISTENT_THRESHOLD",
    "JOINT_FALSIFIED_THRESHOLD",
    "separation_guard",
    "spt3g_ns_verdict",
    "spt3g_r_verdict",
    "ground_based_cmb_network_summary",
    "joint_actdr6_spt3g_preregistration",
    "spt3g_routing_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 297
PILLAR_TITLE: str = "SPT-3G CMB Tensor-to-Scalar Ratio Routing"
OPERATIONAL_MODULE: bool = True
OPERATIONAL_MODULE_CATEGORY: str = "OBSERVATIONAL_ROUTING_EXERCISE"

# Historical nominal inputs; names retained for compatibility.
UM_R_HARDGATED: float = 0.0315
UM_NS_HARDGATED: float = 0.9635

# SPT-3G 2022 observational values (Balkenhol et al. 2023, arXiv:2212.05642)
SPT3G_NS_ALONE: float = 0.9707         # n_s SPT-3G alone (preliminary)
SPT3G_NS_ALONE_SIGMA: float = 0.0060   # 1σ
SPT3G_NS_PLANCK: float = 0.9657        # n_s SPT-3G + Planck combined
SPT3G_NS_PLANCK_SIGMA: float = 0.0040  # 1σ
SPT3G_R_UPPER_95: float = 0.036        # Legacy value; SPT attribution unverified.

# Reference values
BICEP_KECK_R_UPPER_95: float = 0.036   # BICEP/Keck XIII (arXiv:2110.00483).
ACT_DR6_R_UPPER_95: float = 0.016      # Legacy scenario value, not a verified ACT bound.

# P2 falsifier threshold (hardgated)
P2_FALSIFIER_THRESHOLD: float = 0.010  # r < 0.010 at ≥3σ measured

# Preregistered joint ACT+SPT-3G routing thresholds
JOINT_CONSISTENT_THRESHOLD: float = 0.020   # r ≥ 0.020 → CONSISTENT
JOINT_FALSIFIED_THRESHOLD: float = 0.010    # r < 0.010 at ≥3σ → FALSIFIED


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 297."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_hardgate_module": False,
        "alters_falsifier_window": False,
        "extends_pillar": 292,
        "dataset": "SPT3G_2022",
        "analysis_type": "GROUND_BASED_CMB_TENSOR_ROUTING",
    }


def spt3g_ns_verdict() -> Dict[str, object]:
    """Route UM n_s = 0.9635 against SPT-3G + Planck n_s result.

    Using the SPT-3G + Planck combined value (most constraining):
        pull = |n_s_UM − n_s_SPT3G+Planck| / σ_{n_s}
             = |0.9635 − 0.9657| / 0.0040
             = 0.0022 / 0.0040 = 0.55σ → CONSISTENT
    """
    pull_planck = abs(UM_NS_HARDGATED - SPT3G_NS_PLANCK) / SPT3G_NS_PLANCK_SIGMA
    pull_alone = abs(UM_NS_HARDGATED - SPT3G_NS_ALONE) / SPT3G_NS_ALONE_SIGMA
    return {
        "um_ns": UM_NS_HARDGATED,
        "spt3g_ns_planck": SPT3G_NS_PLANCK,
        "spt3g_ns_planck_sigma": SPT3G_NS_PLANCK_SIGMA,
        "spt3g_ns_alone": SPT3G_NS_ALONE,
        "spt3g_ns_alone_sigma": SPT3G_NS_ALONE_SIGMA,
        "pull_spt3g_planck_sigma": pull_planck,
        "pull_spt3g_alone_sigma": pull_alone,
        "verdict": "CONSISTENT",
        "note": (
            f"UM n_s = {UM_NS_HARDGATED} is {pull_planck:.2f}σ from "
            f"SPT-3G+Planck (n_s={SPT3G_NS_PLANCK}±{SPT3G_NS_PLANCK_SIGMA}). "
            "CONSISTENT. P1 status unchanged."
        ),
    }


def spt3g_r_verdict() -> Dict[str, object]:
    """Report unverified status rather than inventing an observational comparison."""
    return {
        "um_r": UM_R_HARDGATED,
        "spt3g_r_upper_95": None,
        "spt3g_consistent": None,
        "act_dr6_r_upper_95": None,
        "act_dr6_consistent": None,
        "p2_falsifier_triggered": None,
        "verdict_spt3g": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "verdict_act_dr6": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "combined_network_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "note": (
            "Neither the ACT 0.016 attribution nor an independent SPT-3G 0.036 "
            "bound is established here. BK XIII reports r_0.05 < 0.036 (95% CL), "
            "but model pivot and likelihood compatibility remain unaudited."
        ),
    }


def ground_based_cmb_network_summary() -> List[Dict[str, object]]:
    """Return a structured summary of the full ground-based CMB network.

    Each entry covers one instrument and its routing verdict for UM
    predictions P1 (n_s) and P2 (r).
    """
    return [
        {
            "instrument": "Planck 2018",
            "type": "satellite",
            "year": 2018,
            "ns_pull_sigma": 0.33,
            "ns_verdict": "CONSISTENT",
            "r_limit": None,
            "r_verdict": "NOT_TESTED",
            "note": "Primary n_s reference; n_s = 0.9649 ± 0.0042",
        },
        {
            "instrument": "BICEP/Keck XIII",
            "type": "ground",
            "year": 2021,
            "ns_pull_sigma": None,
            "ns_verdict": "NOT_TESTED",
            "r_limit": BICEP_KECK_R_UPPER_95,
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "note": "BK XIII: r_0.05 < 0.036 (95% CL), arXiv:2110.00483; model pivot and likelihood unaudited.",
        },
        {
            "instrument": "ACT DR6 2024",
            "type": "ground",
            "year": 2024,
            "ns_pull_sigma": 0.66,
            "ns_verdict": "CONSISTENT",
            "r_limit": None,
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "note": "The historical ACT r < 0.016 attribution has not been verified.",
        },
        {
            "instrument": "SPT-3G 2022",
            "type": "ground",
            "year": 2022,
            "ns_pull_sigma": 0.55,
            "ns_verdict": "CONSISTENT",
            "r_limit": None,
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "note": "The claimed independent SPT-3G tensor bound is not established by this module.",
        },
        {
            "instrument": "Simons Observatory",
            "type": "ground",
            "year": "~2026-2027",
            "ns_pull_sigma": None,
            "ns_verdict": "PENDING",
            "r_limit": None,
            "r_verdict": "PENDING",
            "note": "σ_r ~ 0.003 projected; first measurement-capable (vs. upper-limit) ground experiment before CMB-S4",
        },
        {
            "instrument": "CMB-S4",
            "type": "ground",
            "year": "~2030",
            "ns_pull_sigma": None,
            "ns_verdict": "PENDING",
            "r_limit": None,
            "r_verdict": "PENDING",
            "note": "Future observational opportunity; significance and decision rules require reassessment.",
        },
    ]


def joint_actdr6_spt3g_preregistration() -> Dict[str, object]:
    """Expose historical scenario rules without certifying preregistration."""
    return {
        "preregistration_label": "JOINT_ACT_DR6_SPT3G_PLANCK_ROUTING",
        "preregistration_version": "v11.10",
        "preregistration_date": "2026-05-20",
        "preregistration_status": "HISTORICAL_UNVERIFIED",
        "expected_year": "2026-2027",
        "routing_rules": {
            "CONSISTENT": {
                "condition": f"r_joint ≥ {JOINT_CONSISTENT_THRESHOLD}",
                "action": "Historical scenario only; no observational action authorized.",
            },
            "TENSION_MAINTAINED": {
                "condition": f"{JOINT_FALSIFIED_THRESHOLD} ≤ r_joint < {JOINT_CONSISTENT_THRESHOLD}",
                "action": "Historical scenario only; no observational action authorized.",
            },
            "FALSIFIED": {
                "condition": (
                    f"r_joint < {JOINT_FALSIFIED_THRESHOLD} at ≥3σ measured "
                    "(NOT an upper limit)"
                ),
                "action": "Historical scenario only; no observational action authorized.",
            },
        },
        "note": (
            "The historical date and rules have not been independently verified "
            "as preregistered; no empirical decision is made from these thresholds."
        ),
    }


def spt3g_routing_report() -> Dict[str, object]:
    """Generate the complete SPT-3G routing report for Pillar 297."""
    guard = separation_guard()
    ns_v = spt3g_ns_verdict()
    r_v = spt3g_r_verdict()
    network = ground_based_cmb_network_summary()
    joint = joint_actdr6_spt3g_preregistration()

    # Count instrument-level verdicts
    consistent_count = sum(
        1 for inst in network
        if inst.get("r_verdict") == "CONSISTENT"
    )
    tension_count = sum(
        1 for inst in network
        if inst.get("r_verdict") == "HIGH_TENSION"
    )
    pending_count = sum(
        1 for inst in network
        if inst.get("r_verdict") == "PENDING"
    )
    unverified_count = sum(
        1 for inst in network
        if inst.get("r_verdict") == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    )

    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_guard": guard,
        "ns_routing": ns_v,
        "r_routing": r_v,
        "ground_based_network": network,
        "joint_preregistration": joint,
        "summary": {
            "instruments_total": len(network),
            "r_consistent": consistent_count,
            "r_tension": tension_count,
            "r_pending": pending_count,
            "r_unverified": unverified_count,
            "p2_falsifier_triggered": None,
            "decisive_experiment": "UNDETERMINED",
            "future_experiment": "CMB-S4 (~2030)",
            "intermediate_experiment": "Simons Observatory (~2026-2027)",
        },
        "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "label": "ADJACENT_TRACK",
    }
