# SPDX-License-Identifier: LicenseRef-DefensivePublicCommons-1.0
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Tests for Pillar 349 — r vs ACT DR6 Bayesian Routing Package."""
import math
import pytest
from src.core.pillar349_act_dr6_r_routing import (
    ADJACENCY_TRACK_LABEL, PILLAR_NUMBER, PILLAR_TITLE,
    R_BRAIDED_LO, R_BRAIDED_NLO, R_BRAIDED_NNLO,
    R_ACT_DR6_LIMIT, R_ACT_DR6_CENTRAL, R_ACT_SIGMA,
    DELTA_LOOP_NLO, DELTA_LOOP_NNLO, C_S, RHO_WZW,
    r_braided_loop_budget, bayesian_posterior_r, bayesian_tension_sigma,
    so_routing, cmbs4_routing, litebird_routing, r_routing_protocol,
    act_dr6_certificate, separation_guard,
)


# ── Identity ─────────────────────────────────────────────────────────────────────

def test_module_identity():
    assert ADJACENCY_TRACK_LABEL == "NON_HARDGATE_ADJACENT"
    assert PILLAR_NUMBER == 349


def test_constants():
    assert C_S == pytest.approx(12 / 37, rel=1e-10)
    assert R_BRAIDED_LO == pytest.approx(0.0315, rel=1e-10)
    assert R_ACT_DR6_LIMIT == 0.016


def test_nlo_less_than_lo():
    assert R_BRAIDED_NLO < R_BRAIDED_LO


def test_nnlo_less_than_nlo():
    assert R_BRAIDED_NNLO < R_BRAIDED_NLO


def test_loop_corrections_small():
    assert DELTA_LOOP_NLO < 0.01   # < 1%
    assert DELTA_LOOP_NNLO < 1e-4  # < 0.01% (NLO² ~ 3e-5)


# ── Loop Budget ─────────────────────────────────────────────────────────────────

def test_loop_budget_finite_scenario():
    result = r_braided_loop_budget()
    assert result["series_type"] == "ASSUMED_FINITE_PRODUCT"
    orders = result["loop_orders"]
    r_vals = [o["r"] for o in orders]
    # Should be monotonically decreasing
    for i in range(len(r_vals) - 1):
        assert r_vals[i] >= r_vals[i + 1]


def test_loop_budget_does_not_certify_irreducibility():
    result = r_braided_loop_budget()
    assert result["irreducible"] is None
    assert result["below_act_limit"] is None
    assert result["r_min_possible"] is None
    assert result["r_converged"] is None
    assert result["scenario_below_target"] is False


def test_loop_budget_lo():
    result = r_braided_loop_budget()
    assert result["loop_orders"][0]["r"] == pytest.approx(R_BRAIDED_LO)


def test_loop_budget_nlo():
    result = r_braided_loop_budget()
    assert result["loop_orders"][1]["r"] == pytest.approx(R_BRAIDED_NLO, rel=1e-6)


def test_loop_budget_5loops():
    result = r_braided_loop_budget(n_loops=5)
    assert len(result["loop_orders"]) == 6   # 0 through 5
    assert result["last_order_r"] == result["loop_orders"][-1]["r"]


def test_loop_budget_does_not_fake_uncomputed_orders():
    result = r_braided_loop_budget(n_loops=0)
    assert result["r_nnlo"] is None and result["r_3loop"] is None


@pytest.mark.parametrize("kwargs", [
    {"r_lo": 0.0}, {"r_lo": float("nan")}, {"rho": float("inf")},
    {"rho": 4 * math.pi}, {"n_loops": -1}, {"n_loops": True},
])
def test_loop_budget_rejects_invalid_scenarios(kwargs):
    with pytest.raises(ValueError):
        r_braided_loop_budget(**kwargs)


# ── Bayesian Posterior ────────────────────────────────────────────────────────────

def test_gaussian_scenario_is_not_a_posterior():
    result = bayesian_posterior_r()
    assert 0 < result["relative_likelihood"] < 1
    assert result["scope"] == "ASSUMED_GAUSSIAN_SCENARIO_ONLY"
    assert result["posterior_weight"] is None
    assert result["bayes_factor_vs_null"] is None


def test_bayesian_posterior_z_score():
    result = bayesian_posterior_r()
    # z = (r_NLO - 0) / sigma_ACT
    expected_z = (R_BRAIDED_NLO - R_ACT_DR6_CENTRAL) / R_ACT_SIGMA
    assert result["scenario_z_score"] == pytest.approx(expected_z, rel=1e-6)
    assert result["z_score"] is None


def test_bayesian_posterior_at_act_central_is_max():
    # At the assumed center, the relative Gaussian shape is one.
    result = bayesian_posterior_r(r_um=0.0)
    assert result["relative_likelihood"] == pytest.approx(1.0)


def test_gaussian_scenario_does_not_claim_observational_tension():
    result = bayesian_posterior_r()
    assert result["gaussian_sigma_tension"] is None
    assert result["r_act_central"] is None and result["sigma_act"] is None


@pytest.mark.parametrize("kwargs", [
    {"sigma_act": 0}, {"sigma_act": float("inf")}, {"r_um": float("nan")},
])
def test_gaussian_scenario_rejects_invalid_inputs(kwargs):
    with pytest.raises(ValueError):
        bayesian_posterior_r(**kwargs)


# ── Tension Sigma ────────────────────────────────────────────────────────────────

def test_tension_sigma_is_unassessed():
    assert bayesian_tension_sigma() is None


def test_tension_sigma_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        bayesian_tension_sigma(sigma_act=0)


# ── SO Routing ──────────────────────────────────────────────────────────────────

def test_so_routing_template():
    result = so_routing()
    assert "instrument" in result
    assert "Simons Observatory" in result["instrument"]
    assert result["preregistered"] is None
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


def test_so_routing_consistent():
    # If SO measures r ≈ 0.03 (near UM prediction): CONSISTENT
    result = so_routing(r_so=0.03, sigma_r_so=0.003)
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


def test_so_routing_falsified():
    result = so_routing(r_so=0.005, sigma_r_so=0.003)
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


# ── CMB-S4 Routing ──────────────────────────────────────────────────────────────

def test_cmbs4_routing_template():
    result = cmbs4_routing()
    assert result["preregistered"] is None
    assert "CMB-S4" in result["instrument"]


def test_cmbs4_routing_confirmed():
    result = cmbs4_routing(r_s4=R_BRAIDED_NLO * 0.99)
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


def test_cmbs4_routing_falsified():
    result = cmbs4_routing(r_s4=0.005, sigma_r_s4=0.001)
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


# ── LiteBIRD Routing ─────────────────────────────────────────────────────────────

def test_litebird_routing_template():
    result = litebird_routing()
    assert result["preregistered"] is None
    assert "LiteBIRD" in result["instrument"]
    assert "joint_protocol" in result


def test_litebird_routing_confirmed():
    result = litebird_routing(r_lb=R_BRAIDED_NLO * 1.01)
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert result["joint_protocol"]["beta_status"] == "NOT_ASSESSED"
    assert "[0.22°, 0.38°]" in result["joint_protocol"]["primary_falsifier"]
    assert "[0.29°, 0.31°]" in result["joint_protocol"]["primary_falsifier"]


@pytest.mark.parametrize("router,kwargs", [
    (so_routing, {"sigma_r_so": 0}),
    (cmbs4_routing, {"r_s4": float("nan")}),
    (litebird_routing, {"sigma_r_lb": float("inf")}),
])
def test_instrument_routing_rejects_invalid_inputs(router, kwargs):
    with pytest.raises(ValueError):
        router(**kwargs)


# ── Master Routing Protocol ──────────────────────────────────────────────────────

def test_r_routing_protocol():
    result = r_routing_protocol()
    assert result["current_status"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert result["irreducible_certified"] is None
    assert result["r_um_lo"] == R_BRAIDED_LO
    assert result["r_um_nlo"] == R_BRAIDED_NLO
    assert result["r_act_dr6_limit"] is None
    assert result["historical_scenario_target"] == R_ACT_DR6_LIMIT


def test_r_routing_loop_budget_present():
    result = r_routing_protocol()
    assert "loop_budget" in result
    assert result["loop_budget"]["irreducible"] is None


def test_r_routing_schedule():
    result = r_routing_protocol()
    assert "SO_Year5_2028" in result["routing_schedule"]
    assert "CMB-S4_2030" in result["routing_schedule"]
    assert "LiteBIRD_2032" in result["routing_schedule"]


# ── ACT DR6 Certificate ──────────────────────────────────────────────────────────

def test_act_dr6_certificate():
    cert = act_dr6_certificate()
    assert cert["pillar"] == 349
    assert cert["status"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert cert["certificate_id"] is None
    assert cert["irreducible_at_all_loops"] is None


# ── Separation Guard ─────────────────────────────────────────────────────────────

def test_separation_guard():
    guard = separation_guard()
    assert "SEPARATION_INTACT" in guard
    assert "349" in guard
