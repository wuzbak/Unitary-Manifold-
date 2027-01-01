# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Tests for Pillar 632's conditional tensor scenarios."""
import pytest

from src.core.pillar632_act_r_tension_cmb_s4_readiness import (
    ACT_R_UPPER_95CL,
    BICEP_KECK_R_UPPER_95CL,
    LOOP_CORRECTION_PER_LOOP,
    PERTURBATIVITY_BREAK_LOOPS,
    PILLAR_STATUS,
    R_NLO,
    act_irreducibility_certificate,
    cmb_s4_so_decision_protocol,
    pillar_report,
    tension_trajectory,
)


def test_finite_product_is_scenario_not_irreducibility_certificate():
    result = act_irreducibility_certificate()
    assert result["historical_geometric_value_at_index"] == pytest.approx(
        R_NLO * (1 - LOOP_CORRECTION_PER_LOOP) ** PERTURBATIVITY_BREAK_LOOPS
    )
    assert result["certificate_id"] is None
    assert result["architecture_limit"] is None
    assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"


def test_historical_branch_conditions_do_not_issue_claim_updates():
    protocol = cmb_s4_so_decision_protocol()
    assert protocol["branch_scope"] == "HISTORICAL_SCENARIOS_ONLY"
    assert protocol["pre_registration_reference"] is None
    assert protocol["observational_verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert all("verdict" not in branch and "action" not in branch for branch in protocol["branches"].values())


def test_trajectory_does_not_assert_act_tension_or_bk_consistency():
    trajectory = tension_trajectory()
    assert ACT_R_UPPER_95CL is None
    assert trajectory["act_dr6"]["r_upper"] is None
    assert trajectory["act_dr6"]["tension"] is None
    assert trajectory["bicep_keck_2022"]["r_upper"] == pytest.approx(BICEP_KECK_R_UPPER_95CL)
    assert trajectory["bicep_keck_2022"]["consistent_with_um"] is None


def test_report_preserves_unverified_status():
    report = pillar_report()
    assert report["status"] == PILLAR_STATUS == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert report["act_irreducibility_certificate"]["certificate_id"] is None
