# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 298 — historical Simons Observatory routing proposal.

🔵 ADJACENT TRACK — NON_HARDGATE_ADJACENT

The previous ACT DR6 r < 0.016 and SPT-3G r < 0.036 attributions
are unverified. Historical values, release dates, sensitivities and threshold
rules are scenario inputs, not verified observations or forecasts. Tensor
routing is blocked pending a source-backed likelihood, matched pivot and
independently reviewed model and uncertainty. The n_s calculations and routing
are retained as historical, unaudited rules and do not authorize claim changes.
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
    "SO_SIGMA_R_DR1",
    "SO_SIGMA_R_5YR",
    "SO_SIGMA_NS_5YR",
    "SO_DR1_YEAR_EST",
    "SO_5YR_YEAR_EST",
    "SO_FSKY",
    "P1_FALSIFIER_NS_LOW",
    "P1_FALSIFIER_NS_HIGH",
    "P2_FALSIFIER_R_THRESHOLD",
    "SO_ROUTING_CONSISTENT_R",
    "SO_ROUTING_FALSIFIED_R",
    "DOCS_TO_UPDATE",
    "separation_guard",
    "so_r_detection_snr",
    "so_ns_pull",
    "so_dr1_r_routing",
    "so_5yr_r_routing",
    "so_ns_routing",
    "so_preregistration_checklist",
    "so_preregistration_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 298
PILLAR_TITLE: str = "Simons Observatory CMB Preregistration Package"
OPERATIONAL_MODULE: bool = True
OPERATIONAL_MODULE_CATEGORY: str = "PREREGISTRATION_DOCUMENT"

# Historical names retained for compatibility; neither is an observational verdict.
UM_R_HARDGATED: float = 0.0315
UM_NS_HARDGATED: float = 0.9635

# Historical sensitivity and release assumptions; not independently verified.
SO_SIGMA_R_DR1: float = 0.006     # DR1 estimate (conservative 1-yr baseline)
SO_SIGMA_R_5YR: float = 0.003     # 5-year LAT baseline
SO_SIGMA_NS_5YR: float = 0.002    # 5-year n_s sensitivity
SO_DR1_YEAR_EST: int = 2027       # estimated DR1 release year
SO_5YR_YEAR_EST: int = 2029       # estimated 5-yr data release
SO_FSKY: float = 0.40             # LAT sky coverage fraction

# P1 falsifier bounds
P1_FALSIFIER_NS_LOW: float = 0.955   # n_s < 0.955 at <0.001 → FALSIFIED
P1_FALSIFIER_NS_HIGH: float = 0.972  # n_s > 0.972 at <0.001 → FALSIFIED

# P2 falsifier threshold
P2_FALSIFIER_R_THRESHOLD: float = 0.010  # r < 0.010 at ≥3σ *measured* → FALSIFIED

# Preregistered SO routing thresholds
SO_ROUTING_CONSISTENT_R: float = 0.020    # r ≥ 0.020 (central value) → CONSISTENT
SO_ROUTING_FALSIFIED_R: float = 0.010     # r < 0.010 at ≥3σ → FALSIFIED

# Documents to update upon SO measurement
DOCS_TO_UPDATE: List[str] = [
    "docs/CLAIM_MASTER_BOARD.md",
    "3-FALSIFICATION/OBSERVATION_TRACKER.md",
    "FALLIBILITY.md",
    "docs/TRUTH_LAYER.md",
    "docs/GATEKEEPER_SUMMARY.md",
    "docs/WAVE_CHANGELOG.md",
    "STATUS.md",
]


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 298."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_hardgate_module": False,
        "alters_falsifier_window": False,
        "preregistration": None,
        "status": "HISTORICAL_PROPOSAL_UNVERIFIED",
        "target_experiment": "Simons Observatory",
        "expected_dr1_year": SO_DR1_YEAR_EST,
        "expected_5yr_year": SO_5YR_YEAR_EST,
    }


def so_r_detection_snr(
    r_true: float = UM_R_HARDGATED,
    sigma_r: float = SO_SIGMA_R_5YR,
) -> Dict[str, object]:
    """Compute the ratio of two supplied scenario values, not a forecast."""
    if not math.isfinite(r_true) or r_true < 0:
        raise ValueError("r_true must be finite and non-negative")
    if not math.isfinite(sigma_r) or sigma_r <= 0.0:
        raise ValueError("sigma_r must be finite and positive")
    snr = r_true / sigma_r
    detectable_3sigma = snr >= 3.0
    detectable_5sigma = snr >= 5.0
    return {
        "r_assumed": r_true,
        "sigma_r": sigma_r,
        "snr": snr,
        "detectable_at_3sigma": detectable_3sigma,
        "detectable_at_5sigma": detectable_5sigma,
        "experiment": "Simons Observatory",
        "scope": "HISTORICAL_SCENARIO_ONLY",
        "note": (
            f"For assumed r={r_true} and sigma_r={sigma_r}, r/sigma_r={snr:.1f}. "
            "This arithmetic is not an observational forecast or verdict."
        ),
    }


def so_ns_pull(sigma_ns: float = SO_SIGMA_NS_5YR) -> Dict[str, object]:
    """Compare historical n_s scenario values using an assumed sensitivity."""
    if not math.isfinite(sigma_ns) or sigma_ns <= 0.0:
        raise ValueError("sigma_ns must be finite and positive")
    planck_ns = 0.9649
    pull_from_planck = abs(UM_NS_HARDGATED - planck_ns) / sigma_ns
    pull_from_falsifier_low = abs(UM_NS_HARDGATED - P1_FALSIFIER_NS_LOW) / sigma_ns
    return {
        "um_ns": UM_NS_HARDGATED,
        "planck_ns": planck_ns,
        "sigma_ns": sigma_ns,
        "pull_from_planck_sigma": pull_from_planck,
        "p1_falsifier_low": P1_FALSIFIER_NS_LOW,
        "p1_falsifier_high": P1_FALSIFIER_NS_HIGH,
        "pull_from_falsifier_low_sigma": pull_from_falsifier_low,
        "p1_distinguishable": pull_from_falsifier_low > 2.0,
        "scope": "HISTORICAL_SCENARIO_ONLY",
        "ns_verdict_expected": (
            "CONSISTENT" if pull_from_planck < 2.0 else "TENSION"
        ),
    }


def so_dr1_r_routing(
    r_measured: float,
    sigma_r: float,
) -> Dict[str, object]:
    """Accept an SO tensor input without issuing an observational verdict.

    Parameters
    ----------
    r_measured : float
        Central value of r from SO DR1.
    sigma_r : float
        1σ uncertainty on r.
    """
    if not math.isfinite(r_measured):
        raise ValueError("r_measured must be finite")
    if not math.isfinite(sigma_r) or sigma_r <= 0.0:
        raise ValueError("sigma_r must be finite and positive")
    return {
        "experiment": "Simons Observatory DR1",
        "r_measured": r_measured,
        "sigma_r": sigma_r,
        "um_r": UM_R_HARDGATED,
        "pull_from_um": None,
        "pull_from_zero": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "action": "Verify the published likelihood, pivot, model and uncertainty before any claim update.",
        "p2_falsifier_triggered": None,
    }


def so_5yr_r_routing(
    r_measured: float,
    sigma_r: float,
) -> Dict[str, object]:
    """Accept an SO 5-year tensor input without issuing a verdict."""
    result = so_dr1_r_routing(r_measured, sigma_r)
    result["experiment"] = "Simons Observatory 5-year"
    return result


def so_ns_routing(
    ns_measured: float,
    sigma_ns: float,
) -> Dict[str, object]:
    """Apply historical, unaudited n_s scenario thresholds.

    The returned category is not an observational claim-update authority.

    Parameters
    ----------
    ns_measured : float
        Central value of n_s from SO.
    sigma_ns : float
        1σ uncertainty on n_s.
    """
    if not math.isfinite(ns_measured):
        raise ValueError("ns_measured must be finite")
    if not math.isfinite(sigma_ns) or sigma_ns <= 0.0:
        raise ValueError("sigma_ns must be finite and positive")
    pull_from_um = abs(ns_measured - UM_NS_HARDGATED) / sigma_ns
    outside_falsifier = (
        ns_measured < P1_FALSIFIER_NS_LOW or ns_measured > P1_FALSIFIER_NS_HIGH
    )
    if outside_falsifier and pull_from_um >= 3.0:
        verdict = "FALSIFIED"
    elif pull_from_um < 2.0:
        verdict = "CONSISTENT"
    else:
        verdict = "TENSION"
    return {
        "experiment": "Simons Observatory",
        "ns_measured": ns_measured,
        "sigma_ns": sigma_ns,
        "um_ns": UM_NS_HARDGATED,
        "pull_from_um": pull_from_um,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "scenario_verdict": verdict,
        "action": "Do not update claims from this unaudited historical rule.",
        "p1_falsifier_triggered": None,
        "scenario_falsifier_category": verdict == "FALSIFIED",
        "scope": "HISTORICAL_UNVERIFIED_RULE",
    }


def so_preregistration_checklist() -> List[Dict[str, object]]:
    """Return a review checklist, not automatic claim-update instructions."""
    return [
        {
            "step": 1,
            "action": "Identify the published SO data and primary likelihood",
            "key_quantities": ["r_measured", "sigma_r", "ns_measured", "sigma_ns"],
        },
        {
            "step": 2,
            "action": "Record tensor inputs without issuing an r verdict",
            "module": "pillar298_simons_observatory_preregistration",
        },
        {
            "step": 3,
            "action": "Independently audit the historical n_s routing rule",
            "module": "pillar298_simons_observatory_preregistration",
        },
        {
            "step": 4,
            "action": "Verify source, pivot, conventions and model uncertainty",
        },
        {
            "step": 5,
            "action": "Obtain independent scientific and steward review before claim updates",
        },
        {
            "step": 6,
            "action": "Record reviewed evidence and limitations on applicable truth surfaces",
            "docs": DOCS_TO_UPDATE,
        },
        {
            "step": 7,
            "action": "Document the review and its epistemic scope",
        },
    ]


def so_preregistration_report() -> Dict[str, object]:
    """Generate a historical SO proposal with explicitly unverified status."""
    guard = separation_guard()
    r_snr_dr1 = so_r_detection_snr(sigma_r=SO_SIGMA_R_DR1)
    r_snr_5yr = so_r_detection_snr(sigma_r=SO_SIGMA_R_5YR)
    ns_5yr = so_ns_pull()
    checklist = so_preregistration_checklist()

    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_guard": guard,
        "um_predictions": {
            "r": UM_R_HARDGATED,
            "ns": UM_NS_HARDGATED,
        },
        "so_projections": {
            "sigma_r_dr1": SO_SIGMA_R_DR1,
            "sigma_r_5yr": SO_SIGMA_R_5YR,
            "sigma_ns_5yr": SO_SIGMA_NS_5YR,
            "dr1_year_est": SO_DR1_YEAR_EST,
            "5yr_year_est": SO_5YR_YEAR_EST,
        },
        "r_snr_dr1": r_snr_dr1,
        "r_snr_5yr": r_snr_5yr,
        "ns_pull_5yr": ns_5yr,
        "routing_thresholds": {
            "scope": "HISTORICAL_UNVERIFIED_RULES",
            "r_consistent": SO_ROUTING_CONSISTENT_R,
            "r_falsified_3sigma": SO_ROUTING_FALSIFIED_R,
            "ns_p1_falsifier_low": P1_FALSIFIER_NS_LOW,
            "ns_p1_falsifier_high": P1_FALSIFIER_NS_HIGH,
            "preregistration_version": "v11.10",
            "preregistration_date": "2026-05-20",
        },
        "checklist": checklist,
        "significance": (
            f"The historical assumed r/sigma ratio is {r_snr_5yr['snr']:.1f}. "
            "This is not a verified forecast, detection, or observational verdict."
        ),
        "status": "HISTORICAL_PROPOSAL_UNVERIFIED",
        "decisive_before": None,
    }
