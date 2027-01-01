# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Pillar 764 — historical CMB-S4 / Simons Observatory scenario inputs.

The prior ACT r < 0.016 attribution lacks a verified source. Sensitivities
and branch cutoffs below are historical scenario inputs, not verified
instrument forecasts, likelihoods, observational verdicts, or a certified
readiness protocol. Tensor comparison requires an independent pivot and
likelihood audit.
"""
from __future__ import annotations
import math
from numbers import Real

PILLAR = 764
STATUS = 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
EPISTEMIC_LABEL = 'HISTORICAL_SCENARIO'

# UM predictions
R_UM = 0.0315
NS_UM = 0.9635
NS_PDG = 0.9649
NS_PDG_ERR = 0.0042

# Historical scenario uncertainties; not independently verified forecasts.
SIGMA_R_S4 = 0.003
SIGMA_NS_S4 = 0.002
SIGMA_R_SO = 0.005

# Historical, unvalidated scenario thresholds.
BRANCH_A_R_RANGE = (0.025, 0.040)
BRANCH_B_R_RANGE = (0.010, 0.025)
BRANCH_C_R_MAX = 0.010
BRANCH_D_R_MIN = 0.040


def r_discrimination_power() -> dict:
    """Report arithmetic ratios without certifying instrument performance."""
    disc_s4 = R_UM / SIGMA_R_S4
    disc_so = R_UM / SIGMA_R_SO
    return {
        'r_um': R_UM,
        'sigma_r_s4': SIGMA_R_S4,
        'sigma_r_so': SIGMA_R_SO,
        'scenario_ratio_s4': disc_s4,
        'scenario_ratio_so': disc_so,
        'discrimination_sigma_s4': None,
        'discrimination_sigma_so': None,
        'decision_grade_s4': False,
        'decision_grade_so': False,
        'status': STATUS,
    }


def ns_discrimination_power() -> dict:
    """Report conditional offsets, not future measurements or compatibility."""
    tension_planck = abs(NS_UM - NS_PDG) / NS_PDG_ERR
    tension_s4 = abs(NS_UM - NS_PDG) / SIGMA_NS_S4
    return {
        'ns_um': NS_UM,
        'ns_pdg': NS_PDG,
        'scenario_offset_planck_units': tension_planck,
        'scenario_offset_s4_units': tension_s4,
        'tension_planck_sigma': None,
        'tension_s4_sigma': None,
        'compatible_1sigma_planck': None,
        'compatible_1sigma_s4': None,
        'status': 'COMPARISON_NOT_ASSESSED',
    }


def verdict_routing(r_measured: float, r_error: float) -> str:
    """Validate a scenario input and withhold unaudited verdicts."""
    for name, value in (('r_measured', r_measured), ('r_error', r_error)):
        if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value):
            raise ValueError(f'{name} must be a finite real number')
    if r_error <= 0:
        raise ValueError('r_error must be positive')
    return STATUS


def cmb_s4_simons_readiness() -> dict:
    """Return historical scenarios without readiness or claim-update authority."""
    r_disc = r_discrimination_power()
    ns_disc = ns_discrimination_power()

    self_verdict = verdict_routing(R_UM, SIGMA_R_S4)

    return {
        'pillar': PILLAR,
        'label': STATUS,
        'status': STATUS,
        'epistemic_label': EPISTEMIC_LABEL,
        'experiments': {
            'CMB-S4': {'sigma_r': SIGMA_R_S4, 'sigma_ns': SIGMA_NS_S4, 'decision_grade': False},
            'SO': {'sigma_r': SIGMA_R_SO, 'decision_grade': r_disc['decision_grade_so']},
        },
        'discrimination': {
            'r': r_disc,
            'ns': ns_disc,
        },
        'verdict_branches': {
            'A': {'range': BRANCH_A_R_RANGE, 'verdict': None},
            'B': {'range': BRANCH_B_R_RANGE, 'verdict': None},
            'C': {'r_max': BRANCH_C_R_MAX, 'verdict': None},
            'D': {'r_min': BRANCH_D_R_MIN, 'verdict': None},
        },
        'um_self_verdict': self_verdict,
        'decision_window': None,
        'claim_update_authorized': False,
        'scenario_scope': 'Historical thresholds and sensitivities; not validated forecasts.',
        'honest_note': (
            'The historical ACT r < 0.016 attribution lacks a verified source. '
            'No tensor verdict is authorized without a matched pivot, likelihood, '
            'uncertainty model and independent source review.'
        ),
    }


TEST_EXPECTATIONS = {
    'scalar_checks': {'PILLAR': 764, 'STATUS': STATUS},
    'float_checks': {'R_UM': (0.030, 0.035), 'NS_UM': (0.960, 0.967)},
    'main_function': 'cmb_s4_simons_readiness',
    'required_symbols': [
        'cmb_s4_simons_readiness', 'r_discrimination_power', 'ns_discrimination_power',
        'verdict_routing', 'R_UM', 'NS_UM', 'PILLAR', 'STATUS', 'TEST_EXPECTATIONS',
    ],
    'required_keys': ['pillar', 'label', 'status', 'epistemic_label', 'experiments',
                      'discrimination', 'verdict_branches', 'um_self_verdict',
                      'decision_window', 'honest_note'],
    'forbidden_keys': ['toe_score'],
}
