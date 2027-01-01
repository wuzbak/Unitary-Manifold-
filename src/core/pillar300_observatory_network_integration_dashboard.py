# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 300 — Observatory Network Integration Dashboard.

🔵 ADJACENT TRACK — NON_HARDGATE_ADJACENT

This is a historical, largely hardcoded v11.10 snapshot, not a live feed or
an independently verified preregistration registry. Tensor comparisons and
decision rules require source, pivot, likelihood and derivation reassessment;
the listed n_s and other lanes have not been independently audited here.
LiteBIRD's primary beta window and gap remain as listed below.
"""
from __future__ import annotations

import math
from typing import Dict, List, Optional

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    "NETWORK_VERSION",
    "NETWORK_DATE",
    "separation_guard",
    "build_network_table",
    "observatory_network_status",
    "query_experiment",
    "experiments_by_status",
    "falsifier_priority_matrix",
    "upcoming_decision_windows",
    "network_integration_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 300
PILLAR_TITLE: str = "Observatory Network Integration Dashboard"
OPERATIONAL_MODULE: bool = True
OPERATIONAL_MODULE_CATEGORY: str = "OBSERVATORY_DASHBOARD"
NETWORK_VERSION: str = "v11.10"
NETWORK_DATE: str = "2026-05-20"


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 300."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_hardgate_module": False,
        "alters_falsifier_window": False,
        "aggregates_pillars": list(range(288, 300)) + [274, 285],
        "milestone": "Pillar 300 — Observatory Control Tower",
        "network_version": NETWORK_VERSION,
    }


def build_network_table() -> List[Dict[str, object]]:
    """Build the complete observatory network table.

    Each entry is a machine-readable record covering one experiment.
    Historical thresholds are not independently verified preregistrations.

    Returns
    -------
    List[Dict]
        Ordered list of observatory entries (ordered by expected date).
    """
    return [
        # ── Active / Completed Data ──────────────────────────────────────────
        {
            "experiment": "ACT DR6",
            "pillar": 288,
            "observable": "n_s, r",
            "um_prediction": {"ns": 0.9635, "r": 0.0315},
            "measurement": {"ns": 0.9660, "ns_sigma": 0.0038,
                            "r_upper_95": None},
            "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "ns_verdict": "CONSISTENT",
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "p_falsifier_triggered": None,
            "expected_year": 2024,
            "data_available": True,
            "action": (
                "The ACT 0.016 attribution is unverified. Reassess sources, "
                "model pivot and likelihood before a tensor verdict."
            ),
            "preregistration_version": "v11.7",
        },
        {
            "experiment": "BICEP/Keck XIII",
            "pillar": None,
            "observable": "r",
            "um_prediction": {"r": 0.0315},
            "measurement": {"r_upper_95": 0.036, "pivot_mpc_inverse": 0.05,
                            "source": "arXiv:2110.00483"},
            "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "ns_verdict": None,
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "p_falsifier_triggered": None,
            "expected_year": 2021,
            "data_available": True,
            "action": "Compare only after model pivot and likelihood compatibility are established.",
            "preregistration_version": "v11.0",
        },
        {
            "experiment": "IceCube / KM3NeT",
            "pillar": 289,
            "observable": "ν flavor ratio, θ_s",
            "um_prediction": {"flavor_ratio": "1:1:1", "theta_s_rad": 0.037},
            "measurement": {"nu_e_frac": 0.49, "nu_e_sigma": 0.10,
                            "consistency_sigma": 2.0},
            "status": "CONSISTENT",
            "ns_verdict": None,
            "r_verdict": None,
            "flavor_verdict": "CONSISTENT",
            "p_falsifier_triggered": False,
            "expected_year": "Ongoing",
            "data_available": True,
            "action": "Monitor KM3NeT 2030 for improved flavor statistics.",
            "preregistration_version": "v11.7",
        },
        {
            "experiment": "LZ Year 2 (Dark Matter)",
            "pillar": 290,
            "observable": "σ_SI (WIMP-nucleon)",
            "um_prediction": {"sigma_si_cm2": 1.0e-77},
            "measurement": {"sigma_si_limit_cm2": 6.6e-48},
            "status": "CONSISTENT",
            "ns_verdict": None,
            "r_verdict": None,
            "dm_verdict": "CONSISTENT_BELOW_LIMIT",
            "orders_below_limit": 29.0,
            "p_falsifier_triggered": False,
            "expected_year": 2024,
            "data_available": True,
            "action": "CONSISTENT by 29 orders of magnitude. Monitor LZ Year 3.",
            "preregistration_version": "v11.7",
        },
        {
            "experiment": "SPT-3G 2022",
            "pillar": 297,
            "observable": "n_s, r",
            "um_prediction": {"ns": 0.9635, "r": 0.0315},
            "measurement": {"ns": 0.9657, "ns_sigma": 0.0040,
                            "r_upper_95": None},
            "status": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "ns_verdict": "CONSISTENT",
            "r_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
            "p_falsifier_triggered": None,
            "expected_year": 2022,
            "data_available": True,
            "action": (
                "The asserted independent SPT-3G tensor bound is unverified; "
                "audit the primary source before assigning a verdict."
            ),
            "preregistration_version": "v11.10",
        },
        # ── Near-Term Preregistered (2026–2029) ─────────────────────────────
        {
            "experiment": "DESI DR3 / Year 5",
            "pillar": 285,
            "observable": "wₐ (dark energy EoS)",
            "um_prediction": {"wa": 0.0},
            "measurement": {"wa_dr2": -0.55, "wa_dr2_sigma": 0.20,
                            "significance_dr2": 2.75},
            "status": "HIGH_TENSION",
            "wa_verdict": "HIGH_TENSION",
            "p_falsifier_triggered": False,
            "expected_year": 2027,
            "data_available": False,
            "action": (
                "DR2 = 2.75σ HIGH_TENSION (not FALSIFIED). Await DR3/Y5 (~2027). "
                "If wₐ ≈ -0.62 at σ=0.18 → 3.44σ FALSIFIED. "
                "Run `full_dr2_gap_report()` within 30 days of DR3 publication."
            ),
            "preregistration_version": "v11.5",
        },
        {
            "experiment": "JUNO DR1",
            "pillar": 274,
            "observable": "Δm²₃₁",
            "um_prediction": {"dm31_ev2": 2.452e-3},
            "measurement": None,
            "status": "PREREGISTERED",
            "dm31_verdict": "PENDING",
            "p_falsifier_triggered": False,
            "expected_year": 2027,
            "data_available": False,
            "action": (
                "Run `juno_dr1_routing(dm31_measured, sigma)` within 24 hrs of DR1. "
                "FALSIFIED if residual ≥ 3%. CONSISTENT if < 1%."
            ),
            "preregistration_version": "v11.7",
        },
        {
            "experiment": "Simons Observatory",
            "pillar": 298,
            "observable": "r, n_s",
            "um_prediction": {"r": 0.0315, "ns": 0.9635},
            "measurement": None,
            "status": "PREREGISTERED",
            "r_verdict": "PENDING",
            "ns_verdict": "PENDING",
            "p_falsifier_triggered": None,
            "expected_year": 2027,
            "data_available": False,
            "action": (
                "Reassess the prediction, observational conventions and "
                "historical routing thresholds before evaluating data."
            ),
            "preregistration_version": "v11.10",
        },
        {
            "experiment": "Hyper-Kamiokande (proton decay)",
            "pillar": 293,
            "observable": "τ(p→e⁺π⁰), τ(p→ν̄K⁺)",
            "um_prediction": {"tau_eplus_pi0_central_yr": 5.0e34},
            "measurement": {"sk_limit_eplus_pi0": 2.4e34},
            "status": "OBSERVABLE_WINDOW_OPEN",
            "tau_verdict": "VIABLE_HK_WINDOW_OPEN",
            "p_falsifier_triggered": False,
            "expected_year": "2024–2034",
            "data_available": False,
            "action": (
                "Run `hyperk_routing(tau_measured)` when HK publishes. "
                "FALSIFIED if τ < SK limit at ≥3σ. "
                "Year-by-year timeline: see Pillar 299."
            ),
            "preregistration_version": "v11.9",
        },
        # ── Long-term (2030–2035) ─────────────────────────────────────────
        {
            "experiment": "CMB-S4",
            "pillar": 292,
            "observable": "r, n_s",
            "um_prediction": {"r": 0.0315, "ns": 0.9635},
            "measurement": None,
            "status": "PREREGISTERED",
            "r_verdict": "PENDING",
            "ns_verdict": "PENDING",
            "p_falsifier_triggered": None,
            "expected_year": 2030,
            "data_available": False,
            "action": (
                "Reassess the prediction, observational conventions and "
                "historical routing thresholds before evaluating data."
            ),
            "preregistration_version": "v11.9",
        },
        {
            "experiment": "LISA",
            "pillar": 294,
            "observable": "Ω_GW",
            "um_prediction": {"omega_gw": 1.0e-15},
            "measurement": None,
            "status": "PREREGISTERED",
            "gw_verdict": "PENDING",
            "p_falsifier_triggered": False,
            "expected_year": 2035,
            "data_available": False,
            "action": (
                "Run `lisa_dr1_routing(omega_gw_measured, sigma)`. "
                "Non-detection (Ω_GW < 10⁻¹²) → CONSISTENT. "
                "Positive detection > 3σ inconsistent with UM KK → REVIEW."
            ),
            "preregistration_version": "v11.9",
        },
        {
            "experiment": "LiteBIRD",
            "pillar": None,
            "observable": "β (cosmic birefringence), r",
            "um_prediction": {"beta_primary_deg": 0.331, "beta_shadow_deg": 0.273,
                              "r": 0.0315},
            "measurement": {"hint_beta_deg": 0.35, "hint_sigma_deg": 0.14},
            "status": "PENDING",
            "beta_verdict": "PENDING — consistent with 0.35±0.14° hint",
            "r_verdict": "PENDING",
            "p_falsifier_triggered": False,
            "expected_year": 2032,
            "data_available": False,
            "action": (
                "PRIMARY FALSIFIER EVENT. Run `classify_beta()` from "
                "litebird_gap_hardening.py immediately. "
                "FALSIFIED if β < 0.22° or β > 0.38° at ≥3σ, or "
                "β ∈ (0.29°, 0.31°) at ≥3σ (inter-sector gap)."
            ),
            "preregistration_version": "v11.0",
        },
    ]


def observatory_network_status() -> Dict[str, object]:
    """Return the full observatory network status table.

    This is a hardcoded snapshot, not automatically refreshed from other modules.

    Returns
    -------
    Dict with:
      - "network_version": str — version of this dashboard
      - "network_date": str — date of last update
      - "experiments": List[Dict] — full network table
      - "summary": Dict — counts by status
      - "open_falsifiers": List[Dict] — active falsifier windows
    """
    table = build_network_table()

    # Status counts
    status_counts: Dict[str, int] = {}
    for entry in table:
        s = entry["status"]
        status_counts[s] = status_counts.get(s, 0) + 1

    # Unknown is distinct from an explicitly untriggered window.
    open_falsifiers = [
        e for e in table
        if e["p_falsifier_triggered"] is False and e["status"] not in ("ROUTED", "CONSISTENT")
    ]

    return {
        "network_version": NETWORK_VERSION,
        "network_date": NETWORK_DATE,
        "total_experiments": len(table),
        "experiments": table,
        "summary": {
            "total": len(table),
            "status_counts": status_counts,
            "p_falsifier_triggered_count": sum(
                1 for e in table if e["p_falsifier_triggered"] is True
            ),
            "p_falsifier_unassessed_count": sum(
                1 for e in table if e["p_falsifier_triggered"] is None
            ),
            "consistent_count": sum(
                1 for e in table
                if e.get("r_verdict") == "CONSISTENT"
                or e.get("flavor_verdict") == "CONSISTENT"
                or e.get("dm_verdict", "").startswith("CONSISTENT")
                or e.get("ns_verdict") == "CONSISTENT"
            ),
        },
        "open_falsifier_windows": open_falsifiers,
        "label": "ADJACENT_TRACK",
    }


def query_experiment(name: str) -> Optional[Dict[str, object]]:
    """Query a single experiment from the network table by name.

    Parameters
    ----------
    name : str
        Experiment name (case-insensitive partial match).

    Returns
    -------
    Dict or None
        The matching experiment entry, or None if not found.
    """
    table = build_network_table()
    name_lower = name.lower()
    matches = [e for e in table if name_lower in e["experiment"].lower()]
    if not matches:
        return None
    return matches[0]


def experiments_by_status(status: str) -> List[Dict[str, object]]:
    """Filter the network table by status.

    Parameters
    ----------
    status : str
        Status string to match (case-sensitive). Examples:
        "CONSISTENT", "HIGH_TENSION", "PREREGISTERED", "ROUTED",
        "PENDING", "OBSERVABLE_WINDOW_OPEN".

    Returns
    -------
    List[Dict]
        All experiments with the given status.
    """
    table = build_network_table()
    return [e for e in table if e["status"] == status]


def falsifier_priority_matrix() -> List[Dict[str, object]]:
    """Return the falsifier priority matrix for all active UM falsifiers.

    Historical list; tensor rules need independent provenance and convention review.
    """
    return [
        {
            "priority": "P.1",
            "falsifier": "LiteBIRD β — primary",
            "condition": "β ∉ [0.22°, 0.38°] at ≥3σ",
            "timeline": "~2032",
            "module": "litebird_gap_hardening.py::classify_beta()",
            "impact": "Eliminates braided-winding mechanism entirely",
            "preregistered_version": "v11.0",
        },
        {
            "priority": "P.2",
            "falsifier": "CMB-S4 r measurement",
            "condition": "r < 0.010 at ≥3σ measured",
            "timeline": "~2030",
            "module": "cmbs4_ns_r_joint_falsifier.py::joint_ns_r_verdict()",
            "impact": "Historical scenario only; empirical decision rule not verified.",
            "decision_rule_status": "HISTORICAL_UNVERIFIED",
            "preregistered_version": "v11.9",
        },
        {
            "priority": "P.3",
            "falsifier": "Simons Observatory r measurement",
            "condition": "r < 0.010 at ≥3σ measured",
            "timeline": "~2027–2029",
            "module": "pillar298_simons_observatory_preregistration.py::so_dr1_r_routing()",
            "impact": "Historical scenario only; empirical decision rule not verified.",
            "decision_rule_status": "HISTORICAL_UNVERIFIED",
            "preregistered_version": "v11.10",
        },
        {
            "priority": "P.4",
            "falsifier": "JUNO Δm²₃₁",
            "condition": "Residual > 3% vs UM at JUNO precision",
            "timeline": "~2027",
            "module": "juno_dr1_preregistration_package.py::juno_dr1_routing()",
            "impact": "Falsifies P17 Δm²₃₁ CONDITIONAL_DERIVATION",
            "preregistered_version": "v11.7",
        },
        {
            "priority": "P.5",
            "falsifier": "DESI DR3 wₐ",
            "condition": "wₐ ≠ 0 at ≥3σ measured",
            "timeline": "~2027",
            "module": "desi_year3_monitor.py::route_desi_y3()",
            "impact": "Falsifies frozen radion (P4 wₐ=0 prediction)",
            "preregistered_version": "v11.5",
        },
        {
            "priority": "P.6",
            "falsifier": "Hyper-Kamiokande proton decay",
            "condition": "τ_measured < SK limit at ≥3σ",
            "timeline": "~2024–2034",
            "module": "pillar293_proton_decay_rate_prediction.py::hyperk_routing()",
            "impact": "Falsifies UM GUT sector (M_GUT / α_GUT derivation)",
            "preregistered_version": "v11.9",
        },
        {
            "priority": "P.7",
            "falsifier": "LiteBIRD β — inter-sector gap",
            "condition": "β ∈ (0.29°, 0.31°) at ≥3σ",
            "timeline": "~2032",
            "module": "litebird_gap_hardening.py::classify_beta()",
            "impact": "Neither (5,7) primary nor (5,6) shadow sector consistent",
            "preregistered_version": "v11.0",
        },
    ]


def upcoming_decision_windows() -> List[Dict[str, object]]:
    """Return the ordered list of upcoming observational decision windows.

    Ordered by expected year.
    """
    return [
        {
            "year": 2027,
            "experiments": ["JUNO DR1", "DESI DR3", "Simons Observatory DR1"],
            "primary_falsifier_window": "DESI DR3 wₐ / JUNO Δm²₃₁",
            "action": (
                "Three major decision points in a single year. "
                "Pre-positioned routing scripts are ready for same-day execution."
            ),
        },
        {
            "year": 2029,
            "experiments": ["Simons Observatory 5-yr"],
            "primary_falsifier_window": "SO 5-yr r measurement",
            "action": (
                "The historical tensor thresholds and projected significance "
                "require source and model-convention reassessment."
            ),
        },
        {
            "year": 2030,
            "experiments": ["CMB-S4"],
            "primary_falsifier_window": "CMB-S4 r measurement (definitive)",
            "action": (
                "Potential tensor measurement; empirical decision rules "
                "require independent reassessment."
            ),
        },
        {
            "year": 2032,
            "experiments": ["LiteBIRD"],
            "primary_falsifier_window": "LiteBIRD β — PRIMARY FALSIFIER (P.1)",
            "action": (
                "PRIMARY FALSIFIER EVENT. Run classify_beta() immediately. "
                "The UM stands or falls on this measurement above all others."
            ),
        },
        {
            "year": 2035,
            "experiments": ["LISA"],
            "primary_falsifier_window": "LISA Ω_GW",
            "action": "Run lisa_dr1_routing(). Non-detection → CONSISTENT.",
        },
    ]


def network_integration_report() -> Dict[str, object]:
    """Generate the complete observatory network integration report.

    This is the top-level aggregate function for Pillar 300.
    """
    guard = separation_guard()
    status = observatory_network_status()
    falsifiers = falsifier_priority_matrix()
    windows = upcoming_decision_windows()

    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "network_version": NETWORK_VERSION,
        "network_date": NETWORK_DATE,
        "adjacency_guard": guard,
        "network_status": status,
        "falsifier_priority_matrix": falsifiers,
        "upcoming_decision_windows": windows,
        "summary": {
            "total_experiments_tracked": status["total_experiments"],
            "active_falsifier_windows": len(falsifiers),
            "upcoming_decision_years": [w["year"] for w in windows],
            "p_falsifier_triggered": (
                True if status["summary"]["p_falsifier_triggered_count"] else
                None if status["summary"]["p_falsifier_unassessed_count"] else False
            ),
            "framework_status": "PARTIALLY_UNASSESSED",
            "primary_falsifier_year": 2032,
            "primary_falsifier_experiment": "LiteBIRD",
        },
        "usage": (
            "Call observatory_network_status() for the historical snapshot. "
            "Call query_experiment(name) for single-experiment deep-dive. "
            "Call experiments_by_status(status) to filter by verdict. "
            "Call falsifier_priority_matrix() for action-ordered falsifier list. "
            "Call upcoming_decision_windows() for the ordered event timeline."
        ),
        "status": "INTEGRATION_DASHBOARD_OPERATIONAL",
        "label": "ADJACENT_TRACK",
        "milestone": "Pillar 300 — Observatory Control Tower",
    }
