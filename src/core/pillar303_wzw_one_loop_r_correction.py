# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Pillar 303 — conditional loop-correction arithmetic (adjacent track).

The retained formulas are an unverified model scenario, not a derived WZW
loop calculation, proof of perturbative convergence, or architecture limit.
The historical ACT r < 0.016 attribution is unverified. In particular, the
implemented reduced mixing increases the calculated sound speed, whereas
the separately implemented r correction decreases r; their physical
relationship is unresolved. The loop caveat and observational comparison
remain open.
"""
from __future__ import annotations

import math
from typing import Dict, List, Tuple

__all__ = [
    "ADJACENCY_TRACK_LABEL",
    "PILLAR_NUMBER",
    "PILLAR_TITLE",
    # Core constants
    "N1",
    "N2",
    "K_CS",
    "RHO_BRAID",
    "C_S_TREE",
    "R_BARE",
    "R_LO",
    # NLO results
    "DELTA_LOOP",
    "RHO_EFF_NLO",
    "C_S_NLO",
    "R_NLO",
    # ACT DR6
    "R_SCENARIO_TARGET",
    "LINEAR_SCENARIO_INDEX_AT_TARGET",
    "ACT_DR6_R_LIMIT_95CL",
    "ACT_DR6_STATUS",
    "LOOPS_NEEDED_FOR_ACT",
    # Functions
    "separation_guard",
    "kinetic_mixing_rho",
    "tree_level_sound_speed",
    "one_loop_delta",
    "rho_eff_nlo",
    "c_s_nlo",
    "r_nlo",
    "nloop_r",
    "loops_needed_to_reach_r",
    "act_dr6_tension_certificate",
    "wzw_loop_correction_report",
]

ADJACENCY_TRACK_LABEL: str = "NON_HARDGATE_ADJACENT"
PILLAR_NUMBER: int = 303
PILLAR_TITLE: str = "Conditional WZW Loop-Correction Scenario"

# ── Core braid constants ──────────────────────────────────────────────────────
N1: int = 5
N2: int = 7
K_CS: int = 74   # = 5² + 7²

# Kinetic mixing from WZW reduction (Pillar 97-B)
RHO_BRAID: float = 2.0 * N1 * N2 / K_CS   # = 70/74 ≈ 0.94595

# Tree-level sound speed: c_s = √(1 − ρ²) = 12/37
C_S_TREE: float = math.sqrt(1.0 - RHO_BRAID**2)  # ≈ 0.32432 ≈ 12/37

# Bare tensor-to-scalar ratio at n_w=5 (Pillar 2 / inflation.py)
R_BARE: float = 96.0 / (float(N1) * 2 * math.pi * math.sqrt(1.0))**2
# More precisely: r_bare at φ* = φ₀_eff/√3 with φ₀_eff = 31.416
R_BARE = 96.0 / (10.0 * math.pi)**2  # ≈ 0.09697
# Pillar 97-B tree-level r_braided:
R_LO: float = R_BARE * C_S_TREE   # ≈ 0.03147

# Use the canonical r_braided = 0.0315 from braided_winding.py
R_LO = 0.0315

# ── One-loop correction ───────────────────────────────────────────────────────
# δ_loop = (ρ/4π)²
DELTA_LOOP: float = (RHO_BRAID / (4.0 * math.pi)) ** 2

# NLO kinetic mixing: ρ_eff = ρ × (1 − (ρ/4π)²)
RHO_EFF_NLO: float = RHO_BRAID * (1.0 - DELTA_LOOP)

# NLO sound speed
C_S_NLO: float = math.sqrt(1.0 - RHO_EFF_NLO**2)

# NLO tensor-to-scalar ratio
R_NLO: float = R_LO * (1.0 - DELTA_LOOP)

# ── ACT DR6 context ───────────────────────────────────────────────────────────
R_SCENARIO_TARGET: float = 0.016
ACT_DR6_R_LIMIT_95CL: float = R_SCENARIO_TARGET  # Legacy API alias.
ACT_DR6_STATUS: str = "OBSERVATIONAL_COMPARISON_UNVERIFIED"

# Historical linear-scenario index for the 0.016 target:
# r_Nloop = R_LO × (1 − N × δ_loop) < 0.016
# N > (R_LO - 0.016) / (R_LO × δ_loop)
LINEAR_SCENARIO_INDEX_AT_TARGET: float = (R_LO - R_SCENARIO_TARGET) / (R_LO * DELTA_LOOP)
LOOPS_NEEDED_FOR_ACT: float = LINEAR_SCENARIO_INDEX_AT_TARGET  # Legacy API alias.


# ── Functions ─────────────────────────────────────────────────────────────────


def separation_guard() -> Dict[str, object]:
    """Non-hardgate separation guard for Pillar 303."""
    return {
        "pillar": PILLAR_NUMBER,
        "title": PILLAR_TITLE,
        "adjacency_label": ADJACENCY_TRACK_LABEL,
        "is_hardgate": False,
        "modifies_toe_score": False,
        "closes_gap": None,
        "certifies": None,
        "open_gap": "WZW_LOOP_CAVEAT_PILLAR97B",
    }


def kinetic_mixing_rho(n1: int, n2: int, k_cs: int) -> float:
    """Kinetic mixing ρ from WZW reduction: ρ = 2n₁n₂/k_CS.

    Parameters
    ----------
    n1, n2 : int
        Braid winding numbers.
    k_cs : int
        Chern-Simons level.

    Returns
    -------
    float
        ρ ∈ (0, 1).
    """
    return 2.0 * n1 * n2 / k_cs


def tree_level_sound_speed(rho: float) -> float:
    """Tree-level braided sound speed c_s = √(1 − ρ²).

    Parameters
    ----------
    rho : float
        Kinetic mixing parameter ρ.

    Returns
    -------
    float
        c_s^(0).
    """
    if not (0 <= rho < 1):
        raise ValueError(f"rho must be in [0, 1), got {rho}")
    return math.sqrt(1.0 - rho**2)


def one_loop_delta(rho: float) -> float:
    """Scenario coefficient δ_loop = (ρ/4π)².

    Parameters
    ----------
    rho : float
        Tree-level kinetic mixing.

    Returns
    -------
    float
        Dimensionless scenario coefficient.
    """
    return (rho / (4.0 * math.pi)) ** 2


def rho_eff_nlo(rho: float) -> float:
    """Scenario effective kinetic mixing: ρ_eff = ρ × (1 − δ_loop).

    Parameters
    ----------
    rho : float
        Tree-level kinetic mixing.

    Returns
    -------
    float
        Assumed effective mixing.
    """
    delta = one_loop_delta(rho)
    return rho * (1.0 - delta)


def c_s_nlo(rho: float) -> float:
    """Scenario sound speed from the assumed effective kinetic mixing.

    Parameters
    ----------
    rho : float
        Tree-level kinetic mixing.

    Returns
    -------
    float
        Sound speed from the assumed effective mixing.
    """
    rho_eff = rho_eff_nlo(rho)
    return math.sqrt(1.0 - rho_eff**2)


def r_nlo(r_lo: float, rho: float) -> float:
    """Scenario tensor ratio: r_NLO = r_LO × (1 − δ_loop).

    Parameters
    ----------
    r_lo : float
        Tree-level r_braided.
    rho : float
        Tree-level kinetic mixing.

    Returns
    -------
    float
        Tensor ratio from the separate assumed correction.
    """
    delta = one_loop_delta(rho)
    return r_lo * (1.0 - delta)


def nloop_r(r_lo: float, rho: float, n_loops: int) -> float:
    """Evaluate the historical linear-in-N scenario, not a loop derivation.

    The implementation rejects N×δ ≥ 1 because its linear factor is then
    nonpositive. This is not a proof of perturbative breakdown or convergence.

    Parameters
    ----------
    r_lo : float
        Tree-level r.
    rho : float
        Kinetic mixing.
    n_loops : int
        Non-negative integer scenario index.

    Returns
    -------
    float
        Value of the linear scenario.
    """
    if not isinstance(n_loops, int) or isinstance(n_loops, bool) or n_loops < 0:
        raise ValueError("n_loops must be a non-negative integer")
    if not math.isfinite(r_lo) or r_lo < 0 or not math.isfinite(rho):
        raise ValueError("r_lo must be finite and non-negative; rho must be finite")
    delta = one_loop_delta(rho)
    correction = n_loops * delta
    if correction >= 1.0:
        raise ValueError(
            f"N×δ = {correction:.2f} ≥ 1: the linear scenario factor is nonpositive."
        )
    return r_lo * (1.0 - correction)


def loops_needed_to_reach_r(r_lo: float, rho: float, r_target: float) -> float:
    """Fractional index where the linear scenario equals r_target.

    Parameters
    ----------
    r_lo : float
        Tree-level r.
    rho : float
        Kinetic mixing.
    r_target : float
        Target r value.

    Returns
    -------
    float
        Fractional scenario index; not a claim about physical loop orders.
    """
    if not all(math.isfinite(value) for value in (r_lo, rho, r_target)):
        raise ValueError("scenario inputs must be finite")
    if r_lo <= 0 or r_target < 0:
        raise ValueError("r_lo must be positive and r_target non-negative")
    if r_target >= r_lo:
        return 0.0
    delta = one_loop_delta(rho)
    if delta == 0:
        raise ValueError("delta_loop = 0: no loop correction")
    n_needed = (r_lo - r_target) / (r_lo * delta)
    return n_needed


def act_dr6_tension_certificate() -> Dict[str, object]:
    """Return conditional arithmetic, not an observational certificate."""
    delta = one_loop_delta(RHO_BRAID)
    r_lo_val = R_LO
    r_nlo_val = r_nlo(r_lo_val, RHO_BRAID)
    c_s_tree_val = tree_level_sound_speed(RHO_BRAID)
    c_s_nlo_val = c_s_nlo(RHO_BRAID)
    n_loops_needed = loops_needed_to_reach_r(r_lo_val, RHO_BRAID, R_SCENARIO_TARGET)

    r_from_sound_speed = r_lo_val * c_s_nlo_val / c_s_tree_val

    return {
        "certificate_type": "CONDITIONAL_SCENARIO_NOT_A_CERTIFICATE",
        "gap_closed": None,
        "pillar": PILLAR_NUMBER,
        "version": "v11.11",
        # Tree-level
        "rho_braid": RHO_BRAID,
        "c_s_tree": c_s_tree_val,
        "r_lo": r_lo_val,
        # One-loop NLO
        "delta_loop": delta,
        "rho_eff_nlo": rho_eff_nlo(RHO_BRAID),
        "c_s_nlo": c_s_nlo_val,
        "r_nlo": r_nlo_val,
        "r_from_sound_speed_scaling": r_from_sound_speed,
        "formula_relationship": "UNRESOLVED",
        "r_nlo_shift_pct": abs(r_nlo_val - r_lo_val) / r_lo_val * 100,
        "act_dr6_r_limit_95cl": None,
        "r_scenario_target": R_SCENARIO_TARGET,
        "exceeds_scenario_target": r_nlo_val > R_SCENARIO_TARGET,
        "act_dr6_still_high_tension_at_nlo": None,
        "loops_needed_to_reach_act_limit": None,
        "linear_scenario_index_at_target": n_loops_needed,
        "perturbativity_breakdown_at_n_loops": None,
        "linear_scenario_zero_crossing": 1.0 / delta,
        "act_dr6_verdict": ACT_DR6_STATUS,
        "wzw_loop_caveat_closed": False,
        "closing_statement": (
            f"The assumed r correction gives {r_nlo_val:.5f}, while scaling r "
            f"with the assumed sound speed gives {r_from_sound_speed:.5f}. "
            "The two formulas are not reconciled. The 0.016 target is a "
            "scenario, not a verified ACT limit; the linear index is not a "
            "proof of loop behavior or perturbative breakdown."
        ),
        "closure_stamp": "OPEN — FORMULA AND OBSERVATIONAL COMPARISON UNVERIFIED",
    }


def wzw_loop_correction_report() -> str:
    """Generate a full human-readable report for Pillar 303."""
    cert = act_dr6_tension_certificate()

    lines = [
        "=" * 72,
        f"Pillar {PILLAR_NUMBER} — {PILLAR_TITLE}",
        "=" * 72,
        "",
        "CONDITIONAL LOOP-CORRECTION SCENARIO",
        "-----------------------",
        f"  ρ (kinetic mixing) = {cert['rho_braid']:.5f}  [= 2×5×7/74 = 70/74]",
        f"  δ_loop = (ρ/4π)²  = {cert['delta_loop']:.6f}",
        f"  c_s (tree level)  = {cert['c_s_tree']:.6f}  [= 12/37]",
        f"  c_s (assumed NLO) = {cert['c_s_nlo']:.6f}",
        f"  r_braided (LO)    = {cert['r_lo']:.5f}",
        f"  r_braided (NLO)   = {cert['r_nlo']:.5f}",
        f"  Scenario shift    = {cert['r_nlo_shift_pct']:.3f}%",
        f"  r from c_s scaling = {cert['r_from_sound_speed_scaling']:.5f}",
        "",
        "CONDITIONAL TARGET ANALYSIS",
        "---------------------------",
        f"  Scenario target: {cert['r_scenario_target']}",
        f"  Linear index at target: {cert['linear_scenario_index_at_target']:.1f}",
        f"  Linear zero crossing: {cert['linear_scenario_zero_crossing']:.1f}",
        f"  Verdict: {cert['act_dr6_verdict']}",
        "",
        "CLOSURE",
        "-------",
        cert["closing_statement"],
        "",
        cert["closure_stamp"],
        "=" * 72,
    ]
    return "\n".join(lines)
