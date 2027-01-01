# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 343 — historical triple-observatory scenario matrix.

The ACT 0.016 value, sensitivities and decision rules are historical scenario
inputs, not verified observations. The Gaussian/uniform-prior calculations
are conditional toy models, not published experiment likelihoods. An
ordering label alone supplies no ordering evidence, so no joint Bayes factor
or framework verdict is issued. LiteBIRD's primary birefringence falsifier
remains separate from these scenarios.
"""
import math

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────────────────────────────────────

N_W = 5
K_CS = 74

# UM predictions (inputs to joint verdict)
R_UM = 0.0315             # tensor-to-scalar ratio
R_UM_SIGMA = 0.002        # UM theory uncertainty on r
WA_UM = 0.0               # dark energy wₐ prediction
MASS_ORDERING_UM = "NORMAL"  # neutrino mass ordering

# Current tensions (from v11.18)
WA_CURRENT_SIGMA = 2.75   # DESI DR2 combined wₐ tension
R_ACT_UPPER = 0.016       # Historical scenario target, not a verified ACT limit

# DESI DR3 projected precision
DESI_DR3_SIGMA_WA = 0.18  # projected σ(wₐ) DESI DR3
DESI_DR3_CENTRAL = -0.55  # DESI DR2 central wₐ

# Simons Observatory projected precision
SO_SIGMA_R = 0.003        # SO 5-year σ(r)

# Falsification thresholds
SIGMA_FALSIFIED = 3.0

# Prior ranges for Bayes factor computation
R_PRIOR_MAX = 0.20        # flat prior on r ∈ [0, 0.20]
WA_PRIOR_RANGE = 4.0      # flat prior on wₐ ∈ [-2, 2]


# ─────────────────────────────────────────────────────────────────────────────
# SEPARATION GUARD
# ─────────────────────────────────────────────────────────────────────────────

def separation_guard() -> dict:
    """Returns track classification."""
    return {
        "pillar": 343,
        "track": "ADJACENT_TRACK_HARDGATE_ADJACENT",
        "hardgate_promotion": False,
        "toe_score_delta": 0,
        "extends": "Observatory Routing Daemon (v11.18) + Pillars 334/335/336",
        "description": (
            "Historical SO/DESI/JUNO scenarios; no observational joint verdict."
        ),
    }


# ─────────────────────────────────────────────────────────────────────────────
# PER-EXPERIMENT BAYES FACTORS
# ─────────────────────────────────────────────────────────────────────────────

def _gaussian_uniform_scenario_factor(
    measured: float, sigma: float, point: float, lower: float, upper: float,
) -> float:
    """Conditional point-vs-uniform factor using the finite Gaussian integral."""
    if not math.isfinite(measured) or not math.isfinite(sigma) or sigma <= 0:
        raise ValueError("measurement must be finite and sigma finite and positive")
    a = (lower - measured) / (sigma * math.sqrt(2))
    b = (upper - measured) / (sigma * math.sqrt(2))
    if a >= 0:
        mass = (math.erfc(a) - math.erfc(b)) / 2
    elif b <= 0:
        mass = (math.erfc(-b) - math.erfc(-a)) / 2
    else:
        mass = 1 - (math.erfc(-a) + math.erfc(b)) / 2
    if mass <= 0:
        raise ArithmeticError("Gaussian prior mass is below numerical precision")
    z = (measured - point) / sigma
    log_factor = (
        -0.5 * z * z + math.log(upper - lower)
        - math.log(math.sqrt(2 * math.pi) * sigma) - math.log(mass)
    )
    return math.exp(log_factor)


def bayes_factor_r(r_measured: float, sigma_r: float) -> float:
    """Return a conditional toy Gaussian factor, not observational evidence."""
    return _gaussian_uniform_scenario_factor(r_measured, sigma_r, R_UM, 0.0, R_PRIOR_MAX)


def bayes_factor_wa(wa_measured: float, sigma_wa: float) -> float:
    """Return a conditional toy Gaussian factor, not observational evidence."""
    return _gaussian_uniform_scenario_factor(
        wa_measured, sigma_wa, WA_UM, -WA_PRIOR_RANGE / 2, WA_PRIOR_RANGE / 2,
    )


def bayes_factor_ordering(ordering_result: str) -> None:
    """Withhold ordering evidence: a label does not specify likelihoods."""
    if ordering_result.upper() not in ("NORMAL", "NO", "PASS", "INVERTED", "IO", "FAIL", "INCONCLUSIVE"):
        raise ValueError("unknown ordering result")
    return None


def joint_bayes_factor(r_measured: float, sigma_r: float,
                        wa_measured: float, sigma_wa: float,
                        ordering: str) -> None:
    """Withhold joint evidence without ordering likelihoods and dependence review."""
    bayes_factor_r(r_measured, sigma_r)
    bayes_factor_wa(wa_measured, sigma_wa)
    bayes_factor_ordering(ordering)
    return None


# ─────────────────────────────────────────────────────────────────────────────
# JOINT VERDICT MATRIX (8 SCENARIOS)
# ─────────────────────────────────────────────────────────────────────────────

SCENARIO_VERDICTS = {
    (True, True, True): ("SCENARIO_ALL_PASS", "Hypothetical three-pass combination."),
    (True, True, False): ("SCENARIO_JUNO_FAIL", "Hypothetical JUNO-fail combination."),
    (True, False, True): ("SCENARIO_DESI_FAIL", "Hypothetical DESI-fail combination."),
    (True, False, False): ("SCENARIO_DESI_JUNO_FAIL", "Hypothetical DESI/JUNO-fail combination."),
    (False, True, True): ("SCENARIO_SO_FAIL", "Hypothetical SO-fail combination."),
    (False, True, False): ("SCENARIO_SO_JUNO_FAIL", "Hypothetical SO/JUNO-fail combination."),
    (False, False, True): ("SCENARIO_SO_DESI_FAIL", "Hypothetical SO/DESI-fail combination."),
    (False, False, False): ("SCENARIO_ALL_FAIL", "Hypothetical three-fail combination."),
}


def classify_so_result(r_measured: float, sigma_r: float) -> tuple:
    """Withhold tensor classification until an independent comparison exists."""
    if not math.isfinite(r_measured) or not math.isfinite(sigma_r) or sigma_r <= 0:
        raise ValueError("r_measured must be finite and sigma_r finite and positive")
    return None, "OBSERVATIONAL_COMPARISON_UNVERIFIED", r_measured, sigma_r


def classify_desi_result(wa_measured: float, sigma_wa: float) -> tuple:
    """Apply the historical DESI scenario threshold, not an observational verdict."""
    if not math.isfinite(wa_measured) or not math.isfinite(sigma_wa) or sigma_wa <= 0:
        raise ValueError("wa_measured must be finite and sigma_wa finite and positive")
    sigma_tension = abs(wa_measured - WA_UM) / sigma_wa
    if sigma_tension >= SIGMA_FALSIFIED:
        return False, "SCENARIO_FAIL", wa_measured, sigma_wa
    return True, "SCENARIO_PASS", wa_measured, sigma_wa


def classify_juno_result(ordering: str, sigma: float = 0.0) -> tuple:
    """Apply historical ordering categories; inconclusive is not a pass."""
    normalized = ordering.upper()
    if normalized not in ("NORMAL", "NO", "INVERTED", "IO", "INCONCLUSIVE"):
        raise ValueError("unknown ordering result")
    if not math.isfinite(sigma) or sigma < 0:
        raise ValueError("ordering sigma must be finite and non-negative")
    if normalized == "INCONCLUSIVE" or sigma < SIGMA_FALSIFIED:
        return None, "SCENARIO_INCONCLUSIVE", ordering, sigma
    if normalized in ("INVERTED", "IO"):
        return False, "SCENARIO_FAIL", ordering, sigma
    return True, "SCENARIO_PASS", ordering, sigma


def run_joint_verdict(r_measured: float, sigma_r: float,
                      wa_measured: float, sigma_wa: float,
                      ordering: str, ordering_sigma: float = 0.0) -> dict:
    """Return scenario categories while withholding an observational verdict.

    Parameters
    ----------
    r_measured : float
        SO measured r value.
    sigma_r : float
        SO measurement uncertainty.
    wa_measured : float
        DESI DR3 measured wₐ.
    sigma_wa : float
        DESI DR3 wₐ uncertainty.
    ordering : str
        JUNO mass ordering result ("NORMAL" or "INVERTED").
    ordering_sigma : float
        JUNO ordering significance.
    """
    so_pass, so_verdict, _, _ = classify_so_result(r_measured, sigma_r)
    desi_pass, desi_verdict, _, _ = classify_desi_result(wa_measured, sigma_wa)
    juno_pass, juno_verdict, _, _ = classify_juno_result(ordering, ordering_sigma)

    return {
        "scenario_key": None,
        "so_result": {"r_measured": r_measured, "sigma_r": sigma_r, "pass": so_pass,
                      "verdict": so_verdict},
        "desi_result": {"wa_measured": wa_measured, "sigma_wa": sigma_wa,
                        "scenario_pass": desi_pass, "scenario_verdict": desi_verdict},
        "juno_result": {"ordering": ordering, "sigma": ordering_sigma,
                        "scenario_pass": juno_pass, "scenario_verdict": juno_verdict},
        "joint_verdict": "OBSERVATIONAL_COMPARISON_UNVERIFIED",
        "joint_description": "Historical scenarios do not establish a framework verdict.",
        "bayes_factor_joint": None,
        "log10_bayes": None,
        "action": "Independently review source likelihoods, model assumptions and dependencies before claim updates.",
    }


# ─────────────────────────────────────────────────────────────────────────────
# PRE-COMPUTED SCENARIO TABLE
# ─────────────────────────────────────────────────────────────────────────────

def precompute_all_scenarios() -> list:
    """Pre-compute all 8 joint scenarios with representative input values."""
    scenarios = []

    # Representative values for pass/fail
    so_configs = [
        (0.0315, SO_SIGMA_R, True),   # PASS: r ≈ 0.03, detected
        (0.001, 0.001, False),        # Hypothetical fail label, not a verdict
    ]
    desi_configs = [
        (0.0, DESI_DR3_SIGMA_WA, True),    # PASS: wₐ = 0 consistent
        (-0.55, DESI_DR3_SIGMA_WA, False), # FAIL: wₐ = -0.55 at 3σ
    ]
    juno_configs = [
        ("NORMAL", 4.0, True),    # PASS: normal ordering confirmed
        ("INVERTED", 3.5, False), # FAIL: inverted ordering confirmed
    ]

    for so_r, so_sig, so_p in so_configs:
        for desi_wa, desi_sig, desi_p in desi_configs:
            for juno_ord, juno_sig, juno_p in juno_configs:
                result = run_joint_verdict(
                    r_measured=so_r, sigma_r=so_sig,
                    wa_measured=desi_wa, sigma_wa=desi_sig,
                    ordering=juno_ord, ordering_sigma=juno_sig,
                )
                scenarios.append({
                    "scope": "HYPOTHETICAL_LABELS_ONLY",
                    "so_pass": so_p,
                    "desi_pass": desi_p,
                    "juno_pass": juno_p,
                    "joint_verdict": result["joint_verdict"],
                    "scenario_label": SCENARIO_VERDICTS[(so_p, desi_p, juno_p)][0],
                    "log10_bayes": result["log10_bayes"],
                })

    return scenarios


def best_case_scenario() -> dict:
    """Best case: all three pass. Scenario #1."""
    return run_joint_verdict(
        r_measured=0.0315, sigma_r=SO_SIGMA_R,
        wa_measured=0.0, sigma_wa=DESI_DR3_SIGMA_WA,
        ordering="NORMAL", ordering_sigma=4.0,
    )


def worst_case_scenario() -> dict:
    """Historical hypothetical inputs associated with scenario #8."""
    return run_joint_verdict(
        r_measured=0.001, sigma_r=0.001,
        wa_measured=-0.90, sigma_wa=DESI_DR3_SIGMA_WA,
        ordering="INVERTED", ordering_sigma=3.5,
    )


def desi_fails_only_scenario() -> dict:
    """DESI fails, SO and JUNO pass. Scenario #3."""
    return run_joint_verdict(
        r_measured=0.0315, sigma_r=SO_SIGMA_R,
        wa_measured=DESI_DR3_CENTRAL, sigma_wa=DESI_DR3_SIGMA_WA,
        ordering="NORMAL", ordering_sigma=4.0,
    )


def so_fails_only_scenario() -> dict:
    """Historical hypothetical inputs associated with scenario #5."""
    return run_joint_verdict(
        r_measured=0.001, sigma_r=0.001,
        wa_measured=0.0, sigma_wa=DESI_DR3_SIGMA_WA,
        ordering="NORMAL", ordering_sigma=4.0,
    )


def pillar343_full_report() -> dict:
    """Full Pillar 343 report."""
    all_scenarios = precompute_all_scenarios()
    best = best_case_scenario()
    worst = worst_case_scenario()

    return {
        "pillar": 343,
        "title": "2027 Triple-Observatory Unified Decision Matrix",
        "status": "NON_HARDGATE_ADJACENT",
        "epistemic_label": "HISTORICAL_SCENARIOS_NOT_OBSERVATIONAL_VERDICTS",
        "experiments": {
            "SIMONS_OBSERVATORY": {
                "observable": "r (tensor-to-scalar ratio)",
                "um_prediction": R_UM,
                "sigma_projected": SO_SIGMA_R,
                "falsification": "Historical rule unverified; compare published likelihood and model first.",
            },
            "DESI_DR3": {
                "observable": "wₐ (dark energy EoS evolution)",
                "um_prediction": WA_UM,
                "sigma_projected": DESI_DR3_SIGMA_WA,
                "current_tension_sigma": WA_CURRENT_SIGMA,
                "falsification": "wₐ ≠ 0 at ≥3σ",
            },
            "JUNO": {
                "observable": "neutrino mass ordering",
                "um_prediction": MASS_ORDERING_UM,
                "falsification": "inverted ordering at ≥3σ",
            },
        },
        "joint_scenario_count": len(all_scenarios),
        "all_scenarios_summary": all_scenarios,
        "scenario_1_all_pass": best["joint_verdict"],
        "scenario_8_all_fail": worst["joint_verdict"],
        "best_case_log10_bayes": best["log10_bayes"],
        "worst_case_log10_bayes": worst["log10_bayes"],
        "execution_protocol": (
            "Independently review each published likelihood, model assumptions, "
            "uncertainty and dependencies before any claim update."
        ),
        "priority_date": None,
        "primary_birefringence_falsifier": (
            "β outside [0.22°, 0.38°] or in the predicted gap [0.29°, 0.31°] "
            "falsifies the braided-winding mechanism."
        ),
    }
