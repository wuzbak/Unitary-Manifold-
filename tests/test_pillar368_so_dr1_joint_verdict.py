# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""tests/test_pillar368_so_dr1_joint_verdict.py"""
from __future__ import annotations
import math
import pytest
from src.core.pillar368_so_dr1_joint_verdict import (
    PILLAR_NUMBER, PILLAR_STATUS, ADJACENCY_TRACK_LABEL,
    R_UM_PREDICTION, SO_DR1_SIGMA_R, SO_FIVEYEAR_SIGMA_R,
    ACT_DR6_R_UPPER_BOUND, ACT_DR6_SIGMA_R,
    ACT_DR6_HISTORICAL_SCENARIO_VALUE, ACT_DR6_HISTORICAL_SCENARIO_SIGMA,
    FALSIFICATION_R_THRESHOLD,
    separation_guard, detection_significance, so_dr1_joint_routing,
    joint_posterior_r, instrument_sensitivity_table,
    so_preregistration_checklist, pillar368_summary,
)


class TestConstants:
    def test_pillar_number(self): assert PILLAR_NUMBER == 368
    def test_status(self): assert PILLAR_STATUS == "ROUTING_INFRASTRUCTURE"
    def test_adjacency(self): assert ADJACENCY_TRACK_LABEL == "HARDGATE_ADJACENT"
    def test_model_scenario_value(self): assert abs(R_UM_PREDICTION - 0.0315) < 1e-5
    def test_so_dr1_sigma(self): assert abs(SO_DR1_SIGMA_R - 0.006) < 1e-5
    def test_so_5yr_sigma(self): assert abs(SO_FIVEYEAR_SIGMA_R - 0.003) < 1e-5
    def test_falsification_threshold(self): assert abs(FALSIFICATION_R_THRESHOLD - 0.010) < 1e-5
    def test_act_dr6_legacy_scenario_alias(self):
        assert abs(ACT_DR6_R_UPPER_BOUND - 0.016) < 1e-5
    def test_act_value_is_explicitly_historical(self):
        assert ACT_DR6_HISTORICAL_SCENARIO_VALUE == ACT_DR6_R_UPPER_BOUND
        assert ACT_DR6_HISTORICAL_SCENARIO_SIGMA == ACT_DR6_SIGMA_R


class TestSeparationGuard:
    def test_returns_string(self): assert isinstance(separation_guard(), str)
    def test_hardgate_adjacent(self): assert "HARDGATE_ADJACENT" in separation_guard()
    def test_mentions_routing(self): assert "ROUTING" in separation_guard().upper()


class TestDetectionSignificance:
    def test_zero_r_zero_sig(self): assert detection_significance(0.0, 0.1) == 0.0
    def test_5sigma_detection(self):
        sig = detection_significance(0.0315, 0.006)
        assert abs(sig - 5.25) < 0.1
    @pytest.mark.parametrize("sigma", [0.0, -0.1, math.nan, math.inf])
    def test_invalid_sigma_rejected(self, sigma):
        with pytest.raises(ValueError):
            detection_significance(1.0, sigma)

    @pytest.mark.parametrize("r", [math.nan, math.inf, -math.inf, "0.1", True])
    def test_invalid_central_value_rejected(self, r):
        with pytest.raises(ValueError):
            detection_significance(r, 0.1)

    def test_positive_for_positive_r(self): assert detection_significance(0.01, 0.005) > 0
    def test_negative_estimate_keeps_signed_ratio(self):
        assert detection_significance(-0.01, 0.005) == -2.0


class TestSoDr1JointRouting:
    def test_returns_dict(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert isinstance(r, dict)

    def test_model_value_is_only_a_scenario(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert r["scenario_classification"] == "UM_PREDICTION_COMPATIBLE_SCENARIO"
        assert r["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
        assert r["scope"] == "NUMERICAL_SCENARIO_ONLY"
        assert r["model_r_scenario_value"] == R_UM_PREDICTION

    def test_detection_cut_boundary_is_scenario_only(self):
        result = so_dr1_joint_routing(0.020, 0.020 / 3.0)
        assert result["scenario_classification"] == "POSITIVE_R_DETECTION_SCENARIO"
        assert result["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"

    def test_low_r_scenario_does_not_issue_falsification(self):
        r = so_dr1_joint_routing(0.004, 0.003)
        assert r["scenario_classification"] == "LOW_R_SCENARIO_NOT_SEPARATED_AT_3SIGMA"
        assert r["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"

    def test_non_low_r_scenario_is_not_an_observational_verdict(self):
        r = so_dr1_joint_routing(0.015, 0.008)
        assert r["verdict"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
        assert "No observational verdict" in r["description"]

    def test_pillar_number_in_result(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert r["pillar"] == PILLAR_NUMBER

    def test_model_scenario_value_in_result(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert abs(r["model_r_scenario_value"] - R_UM_PREDICTION) < 1e-6

    def test_detection_significance_present(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert "scenario_r_over_sigma" in r

    def test_tension_from_um_present(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert "scenario_offset_from_model_sigma" in r

    def test_zero_tension_at_prediction(self):
        r = so_dr1_joint_routing(0.0315, 0.006)
        assert r["scenario_offset_from_model_sigma"] == 0.0

    def test_low_r_separation_boundary_is_strict(self):
        at_boundary = so_dr1_joint_routing(0.001, 0.003)
        below_boundary = so_dr1_joint_routing(0.0009, 0.003)
        assert at_boundary["scenario_classification"] == "LOW_R_SCENARIO_NOT_SEPARATED_AT_3SIGMA"
        assert below_boundary["scenario_classification"] == "LOW_R_SCENARIO_BELOW_THRESHOLD_AT_3SIGMA"

    def test_threshold_boundary_is_not_low_r(self):
        assert so_dr1_joint_routing(0.010, 0.001)["scenario_classification"] != (
            "LOW_R_SCENARIO_BELOW_THRESHOLD_AT_3SIGMA"
        )

    @pytest.mark.parametrize(
        "r,sigma",
        [
            (math.nan, 0.1), (math.inf, 0.1), (0.1, math.nan),
            (0.1, math.inf), (0.1, 0.0), (0.1, -0.1), (True, 0.1),
        ],
    )
    def test_invalid_inputs_rejected(self, r, sigma):
        with pytest.raises(ValueError):
            so_dr1_joint_routing(r, sigma)

    @pytest.mark.parametrize("instrument", ["", "  ", None, 1])
    def test_invalid_instrument_rejected(self, instrument):
        with pytest.raises(ValueError):
            so_dr1_joint_routing(0.03, 0.006, instrument)


class TestJointPosteriorR:
    def test_single_measurement(self):
        p = joint_posterior_r([(0.0315, 0.006, 1.0)])
        assert abs(p["scenario_r_combination"] - 0.0315) < 1e-4

    def test_two_equal_measurements(self):
        p = joint_posterior_r([(0.030, 0.006, 1.0), (0.033, 0.006, 1.0)])
        assert abs(p["scenario_r_combination"] - 0.0315) < 0.002

    def test_empty_returns_none(self):
        p = joint_posterior_r([])
        assert p["scenario_r_combination"] is None
        assert p["scope"] == "INDEPENDENT_GAUSSIAN_SCENARIO_ONLY"

    def test_sigma_shrinks_with_two(self):
        p1 = joint_posterior_r([(0.0315, 0.006, 1.0)])
        p2 = joint_posterior_r([(0.0315, 0.006, 1.0), (0.0315, 0.006, 1.0)])
        assert p2["scenario_sigma_combination"] < p1["scenario_sigma_combination"]

    def test_n_measurements_correct(self):
        p = joint_posterior_r([(0.0315, 0.006, 1.0), (0.0315, 0.006, 1.0)])
        assert p["n_measurements"] == 2

    @pytest.mark.parametrize(
        "measurements",
        [
            [(0.1, 0.0, 1.0)],
            [(0.1, -0.1, 1.0)],
            [(0.1, 0.1, 0.0)],
            [(0.1, 0.1, -1.0)],
            [(math.nan, 0.1, 1.0)],
            [(0.1, math.inf, 1.0)],
            [(0.1, 0.1, math.nan)],
            [(0.1, 0.1)],
        ],
    )
    def test_invalid_measurements_rejected(self, measurements):
        with pytest.raises(ValueError):
            joint_posterior_r(measurements)

    @pytest.mark.parametrize("measurements", [None, "not measurements", [(10**10000, 0.1, 1.0)]])
    def test_invalid_measurement_containers_and_overflow_rejected(self, measurements):
        with pytest.raises(ValueError):
            joint_posterior_r(measurements)

    def test_posterior_labels_scenario_assumptions(self):
        result = joint_posterior_r([(0.03, 0.01, 1.0)])
        assert result["observational_verdict"] == "WITHHELD_UNVERIFIED_LIKELIHOOD_AND_MODEL"
        assert "independent inputs" in result["assumptions"]


class TestInstrumentSensitivityTable:
    def test_returns_list(self): assert isinstance(instrument_sensitivity_table(), list)
    def test_at_least_4_instruments(self): assert len(instrument_sensitivity_table()) >= 4
    def test_so_dr1_present(self):
        names = [t["instrument"] for t in instrument_sensitivity_table()]
        assert any("Simons Observatory DR1" in n for n in names)
    def test_each_has_status(self):
        for t in instrument_sensitivity_table():
            assert "status" in t
    def test_act_dr6_is_not_an_observational_limit(self):
        table = instrument_sensitivity_table()
        act = next(t for t in table if "ACT" in t["instrument"])
        assert "not an upper limit or likelihood" in act["status"]
        assert act["historical_scenario_value"] == ACT_DR6_R_UPPER_BOUND

    def test_bk_xiii_comparator_scope_is_explicit(self):
        bk = next(t for t in instrument_sensitivity_table() if "BK XIII" in t["instrument"])
        assert "unaudited" in bk["status"]


class TestPreregistrationChecklist:
    def test_returns_list(self): assert isinstance(so_preregistration_checklist(), list)
    def test_at_least_4_items(self): assert len(so_preregistration_checklist()) >= 4
    def test_each_has_item(self):
        for item in so_preregistration_checklist():
            assert "item" in item
    def test_each_has_status(self):
        for item in so_preregistration_checklist():
            assert "status" in item
    def test_open_item_for_so(self):
        items = so_preregistration_checklist()
        open_items = [i for i in items if "OPEN" in i["status"]]
        assert len(open_items) >= 1


class TestPillar368Summary:
    def test_pillar(self): assert pillar368_summary()["pillar"] == 368
    def test_status(self): assert pillar368_summary()["status"] == "ROUTING_INFRASTRUCTURE"
    def test_model_value_is_scenario(self):
        assert abs(pillar368_summary()["model_r_scenario_value"] - 0.0315) < 1e-5
    def test_preregistration_withheld(self): assert pillar368_summary()["preregistration_complete"] is False
    def test_falsification_condition(self): assert "0.010" in pillar368_summary()["falsification_condition"]
    def test_litebird_falsifier_is_preserved(self):
        text = pillar368_summary()["litebird_beta_falsifier"]
        assert "[0.22°, 0.38°]" in text
        assert "[0.29°, 0.31°]" in text
