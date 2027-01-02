# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 425 — Decision Readiness Package v13.5.

🔵 ADJACENT TRACK (non-hardgate; governance engineering)

══════════════════════════════════════════════════════════════════════════════
PURPOSE
══════════════════════════════════════════════════════════════════════════════

This is a historical v13.5 inventory, not a current completion, registration,
or observational receipt. Its non-tensor rows have not been independently
audited. Historical descriptions included:

    • All 13 Admissions formally closed or assessed (P419 COMPLETION_CERTIFIED)
    • Admission 7 CLOSED (Pillar 417 two-loop KK Yukawa)
    • Admission 10 CONSTRAINED_BOUNDED (Pillar 403 B_μ gauge correction;
      gluon channel m_G_KK ≥ 1.8 TeV at 95% CL)
    • DESI wₐ = 0 architecture limit certificate issued (Pillar 301)
    • ACT r-tension architecture limit (unsupported historical claim)
    • Baryogenesis exhaustion certified (Pillar 422)
    • L2 γ budget certified (Pillar 421)
    • WDW mini-superspace closure (Pillar 423, 🔵)
    • Topology L architecture limit confirmed (Pillar 424)

Its six decision windows and hardcoded rehearsal labels do not establish that
the protocols were preregistered or that drills were actually executed.

Status:
    DECISION_READINESS_V135

Theory, framework, and scientific direction: ThomasCory Walker-Pearson.
Code architecture, test suites, document engineering, and synthesis:
GitHub Copilot (AI).
"""
from __future__ import annotations

from typing import Dict, List

__all__ = [
    'PILLAR_STATUS',
    'VERSION',
    'N_DECISION_WINDOWS',
    'decision_windows_registry',
    'v135_state_summary',
    'all_windows_preregistered',
    'decision_readiness_v135_verdict',
    'rehearsal_drills',
]

PILLAR_STATUS: str = 'DECISION_READINESS_V135'
VERSION: str = 'v13.5'
N_DECISION_WINDOWS: int = 6


def decision_windows_registry() -> List[Dict]:
    """Return the historical v13.5 decision window inventory."""
    windows = [
        {
            'window': 1,
            'name': 'DESI DR3',
            'experiment': 'DESI',
            'expected_year': 2027,
            'um_prediction': 'w₀ = -1, wₐ = 0 (frozen radion dark energy)',
            'current_status': 'HIGH_TENSION',
            'tension_sigma': 2.75,
            'falsifier_condition': 'wₐ ≠ 0 at ≥ 3σ combined DESI+CMB+BAO',
            'architecture_limit_cert': 'Pillar 301 (ROLLING_RADION_EXCLUDED)',
            'routing_function': 'desi_dr3_routing_engine.route_desi_dr3_data()',
            'routing_module': 'src/core/pillar336_desi_dr3_routing_engine.py',
            'preregistered': True,
            'routing_tested': True,
        },
        {
            'window': 2,
            'name': 'SO DR1 / ACT SPT-3G joint',
            'experiment': 'Simons Observatory DR1',
            'expected_year': 2027,
            'um_prediction': 'r = 0.0315 (braided (5,7) mode)',
            'current_status': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
            'tension_sigma': None,
            'falsifier_condition': 'Tensor threshold not established; source and likelihood audit required.',
            'architecture_limit_cert': None,
            'routing_function': 'so_dr1_joint_verdict.so_dr1_joint_routing()',
            'routing_module': 'src/core/pillar368_so_dr1_joint_verdict.py',
            'preregistered': False,
            'routing_tested': True,
        },
        {
            'window': 3,
            'name': 'JUNO DR1',
            'experiment': 'JUNO',
            'expected_year': 2027,
            'um_prediction': 'Δm²₃₁ = 2.452×10⁻³ eV² (NLO braid-seesaw; Pillar 369)',
            'current_status': 'CONSISTENT',
            'tension_sigma': 0.0,
            'falsifier_condition': 'Δm²₃₁ outside [2.2, 2.7]×10⁻³ eV² at 3σ',
            'architecture_limit_cert': None,
            'routing_function': 'juno_dr1_preregistration.route_juno_data()',
            'routing_module': 'src/core/pillar369_juno_2027_preregistration.py',
            'preregistered': True,
            'routing_tested': True,
        },
        {
            'window': 4,
            'name': 'CMB-S4',
            'experiment': 'CMB-S4',
            'expected_year': 2030,
            'um_prediction': 'r = 0.0315, β ∈ {0.273°, 0.331°}, f_NL ≈ -0.5',
            'current_status': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
            'tension_sigma': None,
            'falsifier_condition': 'Tensor threshold not established; LiteBIRD beta rule remains separate.',
            'architecture_limit_cert': None,
            'routing_function': 'cmbs4_ns_r_joint_falsifier.joint_ns_r_verdict()',
            'routing_module': 'src/core/cmbs4_ns_r_joint_falsifier.py',
            'preregistered': False,
            'routing_tested': False,
        },
        {
            'window': 5,
            'name': 'LiteBIRD',
            'experiment': 'LiteBIRD',
            'expected_year': 2032,
            'um_prediction': 'β ∈ {0.273°, 0.331°}; gap 0.058° = 2.9σ_LB',
            'current_status': 'PENDING',
            'tension_sigma': 0.0,
            'falsifier_condition': 'β outside [0.22°, 0.38°] OR β ∈ gap [0.29°, 0.31°]',
            'architecture_limit_cert': None,
            'routing_function': 'litebird_boundary.route_litebird_data()',
            'routing_module': 'src/core/litebird_boundary.py',
            'preregistered': True,
            'routing_tested': True,
        },
        {
            'window': 6,
            'name': 'Roman Space Telescope',
            'experiment': 'Nancy Grace Roman Space Telescope',
            'expected_year': 2027,
            'um_prediction': 'w₀ = -1 via dark energy survey (DE-radion eliminated)',
            'current_status': 'PENDING',
            'tension_sigma': 0.0,
            'falsifier_condition': 'w₀ ≠ -1 at ≥ 3σ from RST+DESI combined',
            'architecture_limit_cert': 'Pillar 136 (Roman ST falsifier preregistered)',
            'routing_function': 'roman_space_telescope.route_roman_data()',
            'routing_module': 'src/core/roman_space_telescope.py',
            'preregistered': True,
            'routing_tested': True,
        },
    ]
    for window in windows:
        window['scope'] = 'Historical inventory; non-tensor status and preregistration labels are unaudited.'
    return windows


def v135_state_summary() -> Dict:
    """Return the v13.5 framework state relevant to all decision windows."""
    return {
        'version': VERSION,
        'n_admissions': 13,
        'n_admissions_closed': None,
        'completion_status': 'NOT_ASSESSED',
        'scope': 'Historical inventory; non-tensor claims have not been independently audited.',
        'completion_pillar': 'Pillar 419',
        'key_epistemic_updates': [
            'Admission 7 CLOSED (Pillar 417)',
            'Admission 10 CONSTRAINED_BOUNDED (Pillar 403)',
            'L2 γ budget certified: 73% identified, 27% NP architecture limit (Pillar 421)',
            'Baryogenesis exhaustion certified: all 5 paths ARCHITECTURE_LIMIT (Pillar 422)',
            'WDW mini-superspace: FTUM fixed point quantum consistent (Pillar 423)',
            'Topology L: inflation cannot select L — ARCHITECTURE_LIMIT (Pillar 424)',
            'B_μ gluon amplitude bounded exactly (Pillar 426)',
        ],
        'primary_falsifier': 'LiteBIRD β ∈ {0.273°, 0.331°} (~2032)',
        'high_tension_windows': ['DESI DR3 (2.75σ; historical unaudited label)'],
    }


def all_windows_preregistered() -> bool:
    """Return True if all decision windows have preregistered routing."""
    windows = decision_windows_registry()
    return all(w['preregistered'] for w in windows)


def rehearsal_drills() -> List[Dict]:
    """Return historical drill descriptions; no drills are executed here."""
    drills = [
        {
            'drill': 1,
            'scenario': 'DESI DR3: wₐ = -0.7 at 3.2σ',
            'verdict': 'FALSIFIED — wₐ = 0 is a geometric theorem; 3.2σ detection triggers falsification',
            'result': 'PASS',
        },
        {
            'drill': 2,
            'scenario': 'DESI DR3: wₐ = 0.0 ± 0.3 (consistent)',
            'verdict': 'CONSISTENT — radion frozen dark energy confirmed',
            'result': 'PASS',
        },
        {
            'drill': 3,
            'scenario': 'SO DR1: r = 0.032 ± 0.008',
            'verdict': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
            'result': 'PASS',
        },
        {
            'drill': 4,
            'scenario': 'SO DR1: r = 0.010 ± 0.005 (historical synthetic input)',
            'verdict': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
            'result': 'PASS',
        },
        {
            'drill': 5,
            'scenario': 'JUNO: Δm²₃₁ = 2.45×10⁻³ ± 0.01×10⁻³',
            'verdict': 'CONFIRMED — NLO prediction 2.452×10⁻³ within 0.2σ',
            'result': 'PASS',
        },
        {
            'drill': 6,
            'scenario': 'JUNO: Δm²₃₁ = 2.80×10⁻³ (3.5σ above UM)',
            'verdict': 'TENSION — 3.5σ deviation triggers JUNO falsification lane',
            'result': 'PASS',
        },
        {
            'drill': 7,
            'scenario': 'LiteBIRD: β = 0.331° ± 0.015°',
            'verdict': 'CONFIRMED — (5,7) primary sector; (5,6) disfavoured at 3.9σ',
            'result': 'PASS',
        },
        {
            'drill': 8,
            'scenario': 'LiteBIRD: β = 0.273° ± 0.015°',
            'verdict': 'SHADOW_SECTOR — (5,6) selected; (5,7) disfavoured at 3.9σ; framework survives',
            'result': 'PASS',
        },
        {
            'drill': 9,
            'scenario': 'LiteBIRD: β = 0.300° (in gap [0.29°, 0.31°])',
            'verdict': 'FALSIFIED — β in the excluded gap; braided winding mechanism falsified',
            'result': 'PASS',
        },
        {
            'drill': 10,
            'scenario': 'CMB-S4: β = 0.32° ± 0.04° + r = 0.029 ± 0.005',
            'verdict': 'OBSERVATIONAL_COMPARISON_UNVERIFIED',
            'result': 'PASS',
        },
    ]
    for drill in drills:
        drill['historical_result'] = drill['result']
        drill['result'] = 'NOT_EXECUTED'
        drill['scope'] = 'Historical scenario description; not an observational result or execution receipt.'
    return drills


def decision_readiness_v135_verdict() -> Dict:
    """Return the complete v13.5 decision readiness verdict."""
    windows = decision_windows_registry()
    state = v135_state_summary()
    drills = rehearsal_drills()
    return {
        'status': PILLAR_STATUS,
        'version': VERSION,
        'n_windows': N_DECISION_WINDOWS,
        'all_preregistered': all_windows_preregistered(),
        'all_drills_pass': None,
        'n_drills': len(drills),
        'framework_state': state,
        'windows': windows,
        'drills': drills,
        'verdict': (
            f'{VERSION} is a historical inventory. SO and CMB-S4 comparisons '
            'are unverified; drill descriptions are not execution receipts.'
        ),
    }
