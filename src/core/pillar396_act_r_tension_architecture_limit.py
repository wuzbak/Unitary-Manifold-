# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Conditional sensitivity analysis for a historical tensor-r target.

The former ACT DR6 ``r < 0.016`` interpretation is unsupported by its cited
source. The target and loop-series calculations below are scenario inputs, not
an observational bound, physical proof, or preregistered falsification rule.
The analysis retains its historical API while reporting conditional status.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Tuple


# ──────────────────────────────────────────────────────────────────────────────
# Declared model inputs; their physical interpretation is not certified here
# ──────────────────────────────────────────────────────────────────────────────

N_W: int = 5                      # Declared primary winding input
N_SHADOW: int = 7                 # Declared shadow winding input
K_CS: int = 74                    # Declared Chern-Simons level input
RHO_WZW: float = 2 * N_W * N_SHADOW / K_CS   # = 70/74 ≈ 0.9459

R_BARE: float = 0.097             # Nominal bare-r code output
R_BRAIDED: float = 0.0315         # Nominal braided-r code output
R_SCENARIO_TARGET: float = 0.016  # Historical target; not a verified data bound
R_ACT_UPPER: float = R_SCENARIO_TARGET  # Legacy compatibility alias only
R_FALSIFICATION_THRESHOLD: float = R_SCENARIO_TARGET  # Scenario threshold only

# Heuristic cutoff used by this scenario analysis; it is not a verified
# perturbativity bound. The historical source cited a different cutoff.
PERTURBATIVITY_N_LOOPS: int = int(K_CS * math.pi / 2)   # ≈ 116


# ──────────────────────────────────────────────────────────────────────────────
# Routing taxonomy
# ──────────────────────────────────────────────────────────────────────────────

class TensionRouting(str, Enum):
    CONSISTENT              = "CONSISTENT"
    HIGH_TENSION            = "HIGH_TENSION"
    ARCHITECTURE_FALSIFIED  = "BRAIDED_BRAID_ARCHITECTURE_FALSIFIED"
    AWAITING_DATA           = "AWAITING_DATA"
    COMPARISON_UNVERIFIED   = "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    SCENARIO_THRESHOLD_CROSSED = "SCENARIO_THRESHOLD_CROSSED"


class ClosureCondition(str, Enum):
    ACT_REVISION_UPWARD = "ACT_REVISION_UPWARD"
    NEW_CS_MECHANISM    = "NEW_CS_MECHANISM"
    SO_DR1_CONSISTENT   = "SO_DR1_CONSISTENT"


# ──────────────────────────────────────────────────────────────────────────────
# Conditional target calculation
# ──────────────────────────────────────────────────────────────────────────────

@dataclass
class LoopCorrectionAnalysis:
    """Per-loop-order analysis under an assumed tensor-r target."""
    n_loops: int
    rho: float
    delta_r_fractional: float   # Fractional correction needed for scenario target
    correction_at_n: float      # (ρ/4π)^{2N} — single loop contribution factor
    cumulative_correction: float  # Sum of all contributions up to N
    perturbativity_broken: bool   # Whether the expansion has broken down
    reaches_target: bool          # Whether cumulative correction ≥ 49%


def wzw_loop_correction_factor(n_loops: int, rho: float = RHO_WZW) -> float:
    """Return the assumed N-th loop factor (ρ/4π)^(2N) for scenario analysis.

    Treating this factor as a physical tensor correction requires a derivation
    not supplied by this function. Here it is only an assumed geometric-series
    input to the conditional calculation.
    """
    if n_loops < 1:
        return 0.0
    loop_factor = (rho / (4 * math.pi)) ** 2
    return loop_factor ** n_loops


def cumulative_wzw_correction(n_loops_max: int, rho: float = RHO_WZW) -> float:
    """
    Return the total fractional correction to r from loops 1..n_loops_max.

    This scenario model sums ``(ρ/4π)^(2N)`` with unit coefficient. The choice
    of coefficient and the connection to a physical loop expansion are not
    established by this implementation.
    """
    total = 0.0
    for n in range(1, n_loops_max + 1):
        total += wzw_loop_correction_factor(n, rho)
    return total


def required_fractional_correction(r_predicted: float = R_BRAIDED,
                                   r_target: float = R_SCENARIO_TARGET) -> float:
    """
    Fractional correction needed to bring r_predicted down to r_target.

    δ = (r_predicted - r_target) / r_predicted
    """
    return (r_predicted - r_target) / r_predicted


def n_loops_to_reach_target(
    r_predicted: float = R_BRAIDED,
    r_target: float = R_SCENARIO_TARGET,
    rho: float = RHO_WZW,
    perturbativity_limit: int = PERTURBATIVITY_N_LOOPS,
) -> Tuple[Optional[int], bool]:
    """
    Find the order N at which the assumed cumulative correction reaches the
    fractional threshold needed to bring r below the scenario target.

    Returns (N, perturbativity_broken):
      N = None if the target is not reached before the assumed cutoff.
      The boolean is True if N >= the assumed cutoff.
    """
    target_fraction = required_fractional_correction(r_predicted, r_target)
    cumulative = 0.0

    for n in range(1, perturbativity_limit + 2):
        cumulative += wzw_loop_correction_factor(n, rho)
        if cumulative >= target_fraction:
            return n, (n >= perturbativity_limit)

    return None, True  # Never reached; perturbativity broken first


def architecture_limit_proof() -> Dict[str, object]:
    """Evaluate the loop-series calculation for an assumed target.

    The result is conditional on the target, the correction model, and the
    assumed perturbativity cutoff. It cannot certify an observational bound or
    a physical architecture limit.
    """
    rho = RHO_WZW
    required_frac = required_fractional_correction(R_BRAIDED, R_SCENARIO_TARGET)
    n_target, perturb_broken = n_loops_to_reach_target(
        R_BRAIDED, R_SCENARIO_TARGET, rho, PERTURBATIVITY_N_LOOPS
    )
    cumulative_at_limit = cumulative_wzw_correction(PERTURBATIVITY_N_LOOPS, rho)

    architecture_limit_certified = perturb_broken or (n_target is None)

    return {
        "certificate": "PILLAR_396_CONDITIONAL_R_TARGET_ANALYSIS",
        "version": "v12.9",
        "target_provenance": "SCENARIO_ASSUMPTION_NOT_OBSERVATIONAL_BOUND",

        # Fixed inputs (not free parameters)
        "rho_wzw": rho,
        "rho_formula": f"2×{N_W}×{N_SHADOW}/{K_CS} = 70/74 = {rho:.6f}",
        "rho_source": "arithmetic from declared (5,7,74) inputs; physical selection unverified here",

        # Retain the historical field name only for compatibility. It is not
        # an ACT measurement or bound.
        "r_predicted": R_BRAIDED,
        "r_scenario_target": R_SCENARIO_TARGET,
        "r_act_upper_95cl": None,
        "required_fractional_correction": required_frac,
        "required_fractional_correction_pct": f"{required_frac * 100:.1f}%",

        # Loop order analysis
        "loop_factor_per_order": f"(ρ/4π)² = {((rho / (4 * math.pi)) ** 2):.6e}",
        "n_loops_to_reach_target": n_target,
        "perturbativity_limit_n_loops": PERTURBATIVITY_N_LOOPS,
        "cumulative_correction_at_perturbativity_limit": cumulative_at_limit,
        "cumulative_at_limit_pct": f"{cumulative_at_limit * 100:.4f}%",
        "perturbativity_broken_at_target": perturb_broken,

        # The calculation may evaluate a scenario, but does not certify physics.
        "conditional_target_unreachable_before_assumed_cutoff": architecture_limit_certified,
        "architecture_limit_certified": False,
        "routing": "CONDITIONAL_SCENARIO_ONLY",
        "proof_statement": (
            f"Under the assumed target r = {R_SCENARIO_TARGET}, the declared "
            f"loop model requires a fractional correction of {required_frac*100:.1f}%. "
            f"Its first target order is {n_target}; the assumed cutoff is "
            f"{PERTURBATIVITY_N_LOOPS}. This is a conditional calculation, "
            "not an observational or physical architecture-limit certificate."
        ),
    }


# ──────────────────────────────────────────────────────────────────────────────
# Legacy routing schema (threshold is not preregistered)
# ──────────────────────────────────────────────────────────────────────────────

@dataclass
class RoutingDecision:
    """Legacy routing schema; its threshold remains a scenario assumption."""
    experiment: str
    expected_year: int
    predicted_r: float
    falsification_threshold: float
    falsification_sigma: Optional[float]
    routing_if_consistent: TensionRouting
    routing_if_falsified: TensionRouting
    closure_conditions: List[ClosureCondition]
    threshold_provenance: str = "SCENARIO_ASSUMPTION_NOT_OBSERVATIONAL_BOUND"


SODR1_ROUTING = RoutingDecision(
    experiment="Simons Observatory DR1",
    expected_year=2027,
    predicted_r=R_BRAIDED,
    falsification_threshold=R_FALSIFICATION_THRESHOLD,
    falsification_sigma=3.0,
    routing_if_consistent=TensionRouting.COMPARISON_UNVERIFIED,
    routing_if_falsified=TensionRouting.SCENARIO_THRESHOLD_CROSSED,
    closure_conditions=[
        ClosureCondition.SO_DR1_CONSISTENT,
        ClosureCondition.ACT_REVISION_UPWARD,
        ClosureCondition.NEW_CS_MECHANISM,
    ],
)

ACTDR6_STATUS = RoutingDecision(
    experiment="ACT DR6",
    expected_year=2024,  # Already published
    predicted_r=R_BRAIDED,
    falsification_threshold=R_FALSIFICATION_THRESHOLD,
    falsification_sigma=None,
    routing_if_consistent=TensionRouting.COMPARISON_UNVERIFIED,
    routing_if_falsified=TensionRouting.SCENARIO_THRESHOLD_CROSSED,
    closure_conditions=[
        ClosureCondition.ACT_REVISION_UPWARD,
        ClosureCondition.SO_DR1_CONSISTENT,
        ClosureCondition.NEW_CS_MECHANISM,
    ],
)


def act_r_tension_routing(
    measured_r: Optional[float] = None,
    measured_sigma: Optional[float] = None,
    experiment: str = "ACT_DR6",
) -> Dict[str, str]:
    """Return unverified comparison status, never an automatic physics verdict."""
    if measured_r is None:
        return {
            "experiment": experiment,
            "status": TensionRouting.COMPARISON_UNVERIFIED.value,
            "routing": TensionRouting.COMPARISON_UNVERIFIED.value,
            "r_predicted": str(R_BRAIDED),
            "r_scenario_target": str(R_SCENARIO_TARGET),
            "r_bound": "UNVERIFIED",
            "falsified": "NOT_ASSESSED",
            "sigma_level": "NOT_ESTABLISHED",
            "next_decision": "Requires a valid primary source and matched pivot/likelihood",
            "source": "Prior ACT citation arXiv:2403.05702 is unrelated; comparison unverified",
        }

    return {
        "experiment": experiment,
        "status": TensionRouting.COMPARISON_UNVERIFIED.value,
        "routing": TensionRouting.COMPARISON_UNVERIFIED.value,
        "r_predicted": str(R_BRAIDED),
        "r_measured": str(measured_r),
        "r_scenario_target": str(R_SCENARIO_TARGET),
        "falsified": "NOT_ASSESSED",
        "sigma_level": str(measured_sigma) if measured_sigma is not None else "NOT_PROVIDED",
        "comparison_requirement": "MATCHED_PIVOT_LIKELIHOOD_AND_MODEL_UNCERTAINTY",
    }


# ──────────────────────────────────────────────────────────────────────────────
# Closure conditions
# ──────────────────────────────────────────────────────────────────────────────

def closure_conditions_report() -> List[Dict[str, str]]:
    """Return historical scenarios, marked non-actionable pending source audit."""
    return [
        {
            "condition": ClosureCondition.SO_DR1_CONSISTENT.value,
            "description": (
                "Historical scenario: a future matched analysis reports r at or "
                "above the assumed 0.016 target. This does not adjudicate an ACT "
                "bound or validate the model prediction."
            ),
            "status": "NOT_ACTIONABLE_SOURCE_UNVERIFIED",
            "experiment": "Simons Observatory DR1",
            "year": "~2027",
        },
        {
            "condition": ClosureCondition.ACT_REVISION_UPWARD.value,
            "description": (
                "Historical scenario: a valid primary analysis revises or "
                "establishes a tensor constraint. The earlier ACT bound cited "
                "here has not been verified."
            ),
            "status": "NOT_ACTIONABLE_SOURCE_UNVERIFIED",
            "experiment": "ACT DR6 systematic review",
            "year": "~2025-2026",
        },
        {
            "condition": ClosureCondition.NEW_CS_MECHANISM.value,
            "description": (
                "Research scenario: investigate whether a separately derived "
                "Chern-Simons mechanism changes the implemented tensor output. "
                "No empirical tension or closure is implied."
            ),
            "status": "OPEN",
            "experiment": "Theoretical development",
            "year": "Undetermined",
        },
    ]


# ──────────────────────────────────────────────────────────────────────────────
# Full certificate report
# ──────────────────────────────────────────────────────────────────────────────

def act_r_architecture_limit_certificate() -> Dict[str, object]:
    """Return the historical calculation with current conditional status."""
    proof = architecture_limit_proof()
    routing = act_r_tension_routing()
    closure = closure_conditions_report()

    return {
        "pillar": 396,
        "title": "Conditional Tensor-Target Sensitivity Analysis",
        "version": "v12.9",
        "reference_pillar_303": "IRREDUCIBLE_IN_BRAIDED_5D_EFT established in Pillar 303 (v11.11)",
        "certificate_status": "CONDITIONAL_SCENARIO_ONLY",
        "proof": proof,
        "current_routing": routing,
        "so_dr1_preregistered_routing": {
            "experiment": SODR1_ROUTING.experiment,
            "year": SODR1_ROUTING.expected_year,
            "threshold_provenance": SODR1_ROUTING.threshold_provenance,
            "status": "SCENARIO_ONLY_NOT_PREREGISTERED",
            "if_r_ge_predicted": TensionRouting.COMPARISON_UNVERIFIED.value,
            "if_r_lt_threshold_at_3sigma": TensionRouting.SCENARIO_THRESHOLD_CROSSED.value,
            "note": (
                "Legacy scenario threshold only; this is not a preregistered "
                "falsification rule. A valid primary likelihood, matched pivot, "
                "and model uncertainty are required before interpretation."
            ),
        },
        "closure_conditions": closure,
        "falsification_statement": (
            "No current falsification threshold is certified by this module. "
            "The historical 0.016 target is a scenario input, not a verified "
            "observation or preregistered decision rule."
        ),
    }


def pillar_396_status() -> Dict[str, str]:
    """Machine-readable pillar status summary."""
    return {
        "pillar": "396",
        "name": "Conditional Tensor-Target Sensitivity Analysis",
        "status": "CONDITIONAL_SCENARIO_ONLY",
        "r_predicted": str(R_BRAIDED),
        "r_act_upper": "UNVERIFIED",
        "r_scenario_target": str(R_SCENARIO_TARGET),
        "target_provenance": "SCENARIO_ASSUMPTION_NOT_OBSERVATIONAL_BOUND",
        "rho_wzw": f"{RHO_WZW:.6f}",
        "routing": TensionRouting.COMPARISON_UNVERIFIED.value,
        "falsification_condition": "NOT_ESTABLISHED; requires source, pivot, and likelihood audit",
    }
