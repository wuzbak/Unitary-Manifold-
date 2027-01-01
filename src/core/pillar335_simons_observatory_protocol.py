# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 335 — historical Simons Observatory tensor-routing proposal.

The ACT DR6 r < 0.016 citation is unsupported. The historical central value,
uncertainty, loop correction and sensitivity figures below are scenario
inputs, not established empirical results or a validated uncertainty budget.
The numerical chain here does not reproduce its separately assigned central
value, and differs from the braided implementation's correction factor.
Consequently this module does not issue observational verdicts or authorize
claim updates; a published likelihood, matched pivot and independent theory
and uncertainty audit are required first.
"""
import math

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────────────────────────────────────

# UM geometry
N_W = 5
K_CS = 74
PI_KR = 37.0

# Braid pair
N1_BRAID = 5
N2_BRAID = 7

# UM r prediction
R_UM_CENTRAL = 0.0315               # central prediction
R_UM_THEORY_UNCERTAINTY = 0.002     # theory uncertainty

# UM n_s prediction
NS_UM = 0.9635

# Historical scenario value; the legacy name is retained for compatibility.
R_ACT_DR6_UPPER_95CL = 0.016
R_ACT_TENSION_SIGMA = 2.0           # historical scenario assumption only

# BICEP/Keck comparator; pivot and likelihood matching remain unaudited.
R_BICEP_KECK_UPPER_95CL = 0.036

# Simons Observatory projected sensitivity
SO_SIGMA_R_5YR = 0.003              # projected σ(r) 5-year
SO_SIGMA_R_2YR = 0.006              # projected σ(r) 2-year

# Routing thresholds
R_FALSIFIED_UPPER = 0.010           # r < 0.010 at ≥3σ → FALSIFIED
R_TENSION_UPPER = 0.020             # r < 0.020 → HIGH_TENSION
R_CONFIRMED_LOW = 0.025             # r ≥ 0.025 → CONFIRMED range
R_CONFIRMED_HIGH = 0.040            # r ≤ 0.040 → CONFIRMED range
R_ABOVE_UPPER = 0.050               # r > 0.050 → HIGH_TENSION_ABOVE


# ─────────────────────────────────────────────────────────────────────────────
# SEPARATION GUARD
# ─────────────────────────────────────────────────────────────────────────────

def separation_guard() -> str:
    return ("🔵 ADJACENT TRACK — historical SO tensor-routing proposal. "
            "Observational comparison and theoretical uncertainty are unverified; "
            "no claim-status update is authorized.")


# ─────────────────────────────────────────────────────────────────────────────
# BRAIDED WINDING r DERIVATION
# ─────────────────────────────────────────────────────────────────────────────

def braided_sound_speed() -> float:
    """Return the effective braided sound speed c_s for (5,7) mode."""
    # Effective (5,7) KK resonance value
    return 12.0 / 37.0


def sound_speed_correction_factor() -> float:
    """Return the braided correction factor (1 - c_s²/3) applied to r_bare."""
    cs = braided_sound_speed()
    return 1.0 - cs ** 2 / 3.0


def wzw_nlo_loop_correction() -> float:
    """Return the WZW NLO loop correction δ_loop to r (Pillar 303).

    Historical scenario constant; no irreducibility claim is established.
    """
    return 0.0057   # 0.57% NLO correction


def r_bare_from_phi0() -> float:
    """Return the historical scenario's assigned bare-r input."""
    return 0.031


def r_um_prediction() -> dict:
    """Return the full r prediction chain and result."""
    cs = braided_sound_speed()
    correction = sound_speed_correction_factor()
    r_bare = r_bare_from_phi0()
    delta_loop = wzw_nlo_loop_correction()
    r_braided = r_bare * correction
    r_nlo = r_braided * (1.0 + delta_loop)

    return {
        "c_s": cs,
        "c_s_formula": "12/37 (5,7) KK resonance",
        "braiding_correction": correction,
        "r_bare": r_bare,
        "r_braided": r_braided,
        "delta_nlo": delta_loop,
        "r_nlo": r_nlo,
        "r_central": R_UM_CENTRAL,
        "r_theory_uncertainty": R_UM_THEORY_UNCERTAINTY,
        "epistemic_status": "HISTORICAL_SCENARIO_NOT_VALIDATED",
        "free_parameters": None,
        "central_matches_chain": math.isclose(r_nlo, R_UM_CENTRAL, rel_tol=1e-9),
    }


# ─────────────────────────────────────────────────────────────────────────────
# TENSION ANALYSIS
# ─────────────────────────────────────────────────────────────────────────────

def act_dr6_tension_analysis() -> dict:
    """Report that the historical ACT comparison lacks a verified source."""
    return {
        "r_um": R_UM_CENTRAL,
        "historical_scenario_target": R_ACT_DR6_UPPER_95CL,
        "r_act_dr6_upper_95cl": None,
        "excess_factor": None,
        "sigma_act_estimate": None,
        "approximate_tension_sigma": None,
        "tension_level": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "notes": "The cited source does not establish the historical 0.016 ACT bound.",
        "falsification_condition": "Requires a verified likelihood and a matched model comparison.",
    }


def so_detection_significance_if_correct() -> dict:
    """Compute SO detection significance assuming r_UM = 0.0315 is correct."""
    r_um = R_UM_CENTRAL
    sigma_5yr = SO_SIGMA_R_5YR
    sigma_2yr = SO_SIGMA_R_2YR

    snr_5yr = r_um / sigma_5yr
    snr_2yr = r_um / sigma_2yr

    return {
        "r_um": r_um,
        "so_sigma_5yr": sigma_5yr,
        "so_sigma_2yr": sigma_2yr,
        "detection_snr_5yr": snr_5yr,
        "detection_snr_2yr": snr_2yr,
        "detection_sigma_5yr": snr_5yr,
        "detection_statement": (
            f"Under the historical assumptions r={r_um} and σ={sigma_5yr}, "
            f"the illustrative ratio r/σ is {snr_5yr:.1f}; this is not a forecast."
        ),
        "exclusion_statement": (
            "An exclusion requires a published likelihood and a validated model comparison."
        ),
        "scope": "HISTORICAL_SCENARIO_ONLY",
    }


# ─────────────────────────────────────────────────────────────────────────────
# ROUTING PROTOCOL
# ─────────────────────────────────────────────────────────────────────────────

def route_so_dr1(r_measured: float,
                 r_sigma: float,
                 is_measurement: bool = True) -> dict:
    """Accept an input but withhold verdicts pending an audited comparison."""
    if not math.isfinite(r_measured):
        raise ValueError("r_measured must be finite")
    if not math.isfinite(r_sigma) or r_sigma < 0 or (is_measurement and r_sigma == 0):
        raise ValueError("r_sigma must be finite and positive for a measurement, or non-negative for an upper limit")
    if not is_measurement and r_measured < 0:
        raise ValueError("an upper limit must be non-negative")
    return {
        "pillar": 335,
        "experiment": "Simons Observatory DR1",
        "r_measured": r_measured,
        "r_sigma": r_sigma,
        "r_um_prediction": R_UM_CENTRAL,
        "n_sigma_from_um": None,
        "verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "required_actions": [
            "Verify the published likelihood, pivot, model and uncertainty before any claim update."
        ],
        "is_measurement": is_measurement,
        "routing_protocol": "Pillar 335 v11.18 (historical; observational routing blocked)",
    }


# ─────────────────────────────────────────────────────────────────────────────
# PREREGISTRATION MANIFEST
# ─────────────────────────────────────────────────────────────────────────────

def preregistration_manifest() -> dict:
    """Return the historical proposal, explicitly not an active verdict authority."""
    r_pred = r_um_prediction()
    tension = act_dr6_tension_analysis()
    so_detect = so_detection_significance_if_correct()

    return {
        "manifest_version": "v11.18",
        "pillar": 335,
        "theory": "Unitary Manifold (Walker-Pearson 2026)",
        "preregistration_date": "2026-05-22",
        "prediction": {
            "r": R_UM_CENTRAL,
            "r_uncertainty": R_UM_THEORY_UNCERTAINTY,
            "n_s": NS_UM,
            "braided_sound_speed": braided_sound_speed(),
            "epistemic_status": "HISTORICAL_SCENARIO_NOT_VALIDATED",
            "free_parameters": None,
        },
        "derivation_chain": r_pred,
        "current_tension": tension,
        "so_detection_if_correct": so_detect,
        "routing_branches": {
            "FALSIFIED": f"r_SO < {R_FALSIFIED_UPPER} MEASURED at ≥3σ",
            "HIGH_TENSION": f"r_SO < {R_TENSION_UPPER} MEASURED at ≥2σ",
            "CONSISTENT": f"r_SO ∈ [{R_TENSION_UPPER}, {R_CONFIRMED_LOW}]",
            "CONFIRMED": f"r_SO ∈ [{R_CONFIRMED_LOW}, {R_CONFIRMED_HIGH}] at ≥2σ",
            "HIGH_TENSION_ABOVE": f"r_SO > {R_ABOVE_UPPER}",
        },
        "routing_status": "BLOCKED_PENDING_INDEPENDENT_COMPARISON",
        "execution": "Do not update claims from these historical thresholds; independently audit any published result.",
    }


def so_full_report() -> dict:
    """Return the complete Pillar 335 SO verification protocol report."""
    return {
        "pillar": 335,
        "title": "Simons Observatory r=0.0315 Verification Protocol",
        "adjacency": "HARDGATE_ADJACENT",
        "r_um": R_UM_CENTRAL,
        "r_uncertainty": R_UM_THEORY_UNCERTAINTY,
        "act_dr6_tension": act_dr6_tension_analysis()["approximate_tension_sigma"],
        "so_detection_snr": so_detection_significance_if_correct()["detection_snr_5yr"],
        "falsification_condition": "Requires a verified likelihood and a matched model comparison.",
        "preregistration": preregistration_manifest(),
        "separation_guard": separation_guard(),
    }
