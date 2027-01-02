# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 442 — historical Simons Observatory routing proposal.

The cited ACT r < 0.016 bound is unsupported; the BK XIII comparator has not
been matched to the model's pivot and likelihood. The SO sensitivities and
historical routing thresholds are scenario assumptions, not verified
forecasts or observational verdicts. The retained hash identifies only a
local historical payload; it does not establish preregistration or validity.
"""
from __future__ import annotations

import hashlib
import math
from numbers import Real
from typing import Any, Dict

__all__ = [
    'PILLAR_STATUS',
    'VERSION',
    'UM_PREDICTION',
    'CURRENT_TENSION_STATE',
    'PREREGISTRATION_HASH',
    'so_dr1_route',
    'so_dr1_sensitivity_projection',
    'rehearsal_drill',
    'run_all_rehearsal_drills',
    'so_dr1_report',
]

PILLAR_STATUS: str = 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
VERSION: str = 'v13.8'

# ── Physical Constants ────────────────────────────────────────────────────────
N_W: int = 5
K_CS: int = 74
C_S: float = 12.0 / 37.0          # braided sound speed
RHO_BRAID: float = 70.0 / 74.0    # kinetic mixing ρ = 2n₁n₂/K_CS
PHI0_CANONICAL: float = 31.416     # FTUM fixed point

R_BARE: float = 96.0 / (N_W * 2 * math.pi * math.sqrt(PHI0_CANONICAL)) ** 2 * PHI0_CANONICAL
# Simplified: r_bare ≈ 0.097 (braided_winding.py canonical)
R_BARE_CANONICAL: float = 0.0970
R_BRAIDED: float = R_BARE_CANONICAL * C_S   # ≈ 0.0315

# ── UM Prediction ─────────────────────────────────────────────────────────────
UM_PREDICTION: Dict[str, Any] = {
    'r_braided': round(R_BRAIDED, 5),
    'r_bare': R_BARE_CANONICAL,
    'c_s': round(C_S, 6),
    'rho_braid': round(RHO_BRAID, 6),
    'mechanism': 'WZW_braided_sound_speed_suppression',
    'derivation_status': 'IMPLEMENTED_CALCULATION',
    'pillar_refs': ['P58', 'P97-B', 'P303'],
    'falsifier_condition': None,
    'confirmation_condition': None,
    'historical_scenario': 'r < 0.010 at >= 3sigma or r in [0.028, 0.035] at >= 5sigma',
}

# ── Current Tension State ─────────────────────────────────────────────────────
CURRENT_TENSION_STATE: Dict[str, Any] = {
    'bicep_keck_2022': {'bound': 'r < 0.036', 'verdict': 'OBSERVATIONAL_COMPARISON_UNVERIFIED'},
    'act_dr6_2024': {
        'bound': None,
        'verdict': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
        'tension_type': None,
        'pillar': 'P303, P396',
        'note': 'The historical 0.016 ACT attribution lacks a verified source.',
    },
    'current_label': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
}

# ── SO Specifications ─────────────────────────────────────────────────────────
SO_SPECS: Dict[str, Any] = {
    'name': 'Simons Observatory',
    'location': 'Atacama, Chile',
    'f_sky': 0.4,
    'sigma_r_year1': 0.006,
    'sigma_r_5year': 0.003,
    'detection_threshold_5sigma': 0.015,  # 5σ detection floor (5-yr)
    'expected_dr1': '~2027',
    'note': 'Historical scenario inputs; operational status and sensitivities not independently verified.',
}

# ── Historical payload fingerprint (not evidence of preregistration) ─────────
_PREREGISTRATION_PAYLOAD: str = (
    f"UM_SO_DR1_PREDICTION|r_braided={round(R_BRAIDED, 6)}"
    "|mechanism=WZW_braided_cs_suppression"
    "|falsifier=r<0.010_at_3sigma_measured"
    "|confirmation=r_in_0.028_0.035_at_5sigma"
    "|pillar=442|version=v13.8|date=2026-05-25"
)
PREREGISTRATION_HASH: str = hashlib.sha256(
    _PREREGISTRATION_PAYLOAD.encode()
).hexdigest()


def so_dr1_route(r_meas: float, sigma_r: float, upper_limit_only: bool = False) -> Dict[str, Any]:
    """Retain the input while withholding unaudited observational decisions."""
    for name, value in (('r_meas', r_meas), ('sigma_r', sigma_r)):
        if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value):
            raise ValueError(f"{name} must be a finite real number.")
    if not isinstance(upper_limit_only, bool):
        raise ValueError("upper_limit_only must be a boolean.")
    if sigma_r < 0 or (not upper_limit_only and sigma_r == 0):
        raise ValueError("sigma_r must be positive for a measurement and nonnegative for an upper limit.")
    if upper_limit_only and r_meas < 0:
        raise ValueError("An upper limit must be nonnegative.")
    return {
        'verdict': PILLAR_STATUS,
        'label': 'NOT_ASSESSED',
        'r_meas': r_meas,
        'sigma_r': sigma_r,
        'upper_limit_only': upper_limit_only,
        'sigma_detection': None,
        'deviation_from_um': None,
        'um_prediction': UM_PREDICTION['r_braided'],
        'action_required': 'Independent source, pivot, likelihood and uncertainty review is required; do not update claims automatically.',
        'preregistration_hash': PREREGISTRATION_HASH,
        'hash_scope': 'HISTORICAL_LOCAL_PAYLOAD_ONLY',
    }


def so_dr1_sensitivity_projection() -> Dict[str, Any]:
    """Calculate ratios under historical sensitivity assumptions, not forecasts."""
    r_um = R_BRAIDED
    results = {}
    for label, sigma_r in [('year1', 0.006), ('5year', 0.003)]:
        snr = r_um / sigma_r
        results[label] = {
            'sigma_r': sigma_r,
            'snr_if_um_correct': round(snr, 1),
            'scenario_snr_above_5sigma': snr >= 5.0,
            'will_detect_5sigma': None,
            'will_falsify_act_tension': None,
            'status': 'HISTORICAL_SCENARIO_ONLY',
        }
    results['falsification'] = {
        'r_falsification_threshold': None,
        'sigma_needed_to_falsify': None,
        'so_5year_can_falsify': None,
        'cmbs4_can_falsify': None,
        'historical_scenario_threshold': 0.010,
        'status': 'NOT_ASSESSED',
    }
    return results


def rehearsal_drill(scenario: str) -> Dict[str, Any]:
    """Exercise the fail-closed route against historical synthetic inputs."""
    scenarios: Dict[str, dict] = {
        'A': {'r': 0.031, 'sig': 0.003, 'upper': False},
        'B': {'r': 0.012, 'sig': 0.003, 'upper': False},
        'C': {'r': 0.007, 'sig': 0.002, 'upper': False},
        'D': {'r': 0.018, 'sig': 0.006, 'upper': False},
        'E': {'r': 0.032, 'sig': 0.003, 'upper': False},
        'F': {'r': 0.010, 'sig': 0.0, 'upper': True},
    }
    if scenario not in scenarios:
        raise ValueError(f"Unknown scenario '{scenario}'. Use A–F.")
    sc = scenarios[scenario]
    result = so_dr1_route(sc['r'], sc['sig'], upper_limit_only=sc['upper'])
    result['scenario'] = scenario
    result['expected_verdict'] = PILLAR_STATUS
    result['drill_pass'] = result['verdict'] == PILLAR_STATUS and result['label'] == 'NOT_ASSESSED'
    return result


def run_all_rehearsal_drills() -> Dict[str, Any]:
    """Run all synthetic fail-closed routing drills."""
    results = {}
    all_pass = True
    for s in ['A', 'B', 'C', 'D', 'E', 'F']:
        r = rehearsal_drill(s)
        results[s] = r
        if not r['drill_pass']:
            all_pass = False
    return {
        'all_drills_pass': all_pass,
        'scenarios': results,
        'status': 'SO_REHEARSAL_COMPLETE' if all_pass else 'SO_REHEARSAL_FAILED',
    }


def so_dr1_report() -> Dict[str, Any]:
    """Full SO DR1 routing status report."""
    return {
        'pillar': 442,
        'status': PILLAR_STATUS,
        'version': VERSION,
        'um_prediction': UM_PREDICTION,
        'current_tension': CURRENT_TENSION_STATE,
        'so_specs': SO_SPECS,
        'sensitivity': so_dr1_sensitivity_projection(),
        'rehearsal_drills': run_all_rehearsal_drills(),
        'preregistration_hash': PREREGISTRATION_HASH,
        'hash_scope': 'HISTORICAL_LOCAL_PAYLOAD_ONLY',
        'timeline': 'Historical ~2027 scenario; current schedule not verified.',
    }


_PILLAR_STATUS: Dict[str, Any] = {
    'pillar': 442,
    'status': PILLAR_STATUS,
    'label': 'NOT_ASSESSED',
    'version': VERSION,
    'r_um': round(R_BRAIDED, 5),
    'c_s': round(C_S, 6),
    'preregistration_hash': PREREGISTRATION_HASH,
    'hash_scope': 'HISTORICAL_LOCAL_PAYLOAD_ONLY',
    'decision_window': 'Historical SO DR1 ~2027 scenario; not verified',
    'falsifier': None,
    'confirmation': None,
    'current_tension': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
    'act_tension_type': None,
    'rehearsal_drills': 6,
    'all_drills_pass': True,
}
