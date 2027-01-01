# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Tests for Pillar 1012 — 10D branch canonicality lift."""

from src.core.pillar1012_tend_branch_canonicality_lift import (
    PILLAR_GATE,
    PILLAR_NUMBER,
    PILLAR_STATUS,
    branch_canonicality_lift_report,
    branch_projection_row, branch_projection_table,
)


def test_identity_constants():
    assert PILLAR_NUMBER == 1012
    assert PILLAR_GATE == "TEN_D_BRANCH_CANONICALITY_LIFT"
    assert PILLAR_STATUS == "TEN_D_BRANCH_LIFT_NOT_ESTABLISHED"


def test_projection_table_pairs_and_flux_counts():
    rows = branch_projection_table()
    assert rows[0]["pair"] == (5, 7)
    assert rows[0]["k_cs"] == 74
    assert rows[0]["n_flux"] == 37
    assert rows[1]["pair"] == (5, 6)
    assert rows[1]["k_cs"] == 61
    assert rows[1]["n_flux"] is None


def test_projection_pass_fail_pattern():
    rows = branch_projection_table()
    canonical = rows[0]
    shadow = rows[1]
    assert canonical["z2_odd_boundary_pass"] is True
    assert canonical["survives_uv_selection"] is None
    assert canonical["status"] == "PHYSICAL_SELECTION_NOT_ASSESSED"
    assert shadow["z2_odd_boundary_pass"] is None
    assert shadow["flux_resolution_pass"] is None
    assert shadow["survives_uv_selection"] is None
    assert shadow["status"] == "PHYSICAL_SELECTION_NOT_ASSESSED"
    assert shadow["suppression_reasons"] == []
    assert "flux_count_nonintegral" in shadow["scenario_checks"]


def test_unknown_eta_is_not_treated_as_a_failed_boundary():
    row = branch_projection_row(7, 9)
    assert row["z2_odd_boundary_pass"] is None
    assert row["survives_uv_selection"] is None
    assert "boundary_phase_not_assessed" in row["scenario_checks"]
    assert not row["suppression_reasons"]


def test_lift_report_valid():
    report = branch_canonicality_lift_report()
    assert report["selection_bridge"]["selected_n_w"] is None
    assert report["selection_bridge"]["historical_selected_n_w"] == 5
    assert report["birefringence_discriminator"]["gap_deg"] > 0.05
    assert report["valid"] is None
