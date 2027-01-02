# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
# SPDX-License-Identifier: LicenseRef-DefensivePublicCommons-1.0
"""Tests for cmbs4_ns_r_joint_falsifier.py (v10.30)."""
import math
import pytest
from src.core.cmbs4_ns_r_joint_falsifier import (
    NS_FALSIFICATION_WINDOW,
    NS_SIGMA_CMBS4,
    NS_SIGMA_PLANCK,
    R_BICEP_UPPER,
    R_FALSIFICATION_LOWER,
    R_SIGMA_CMBS4,
    UM_NS,
    UM_R,
    cmbs4_readiness_report,
    cmbs4_signal_ellipse,
    joint_ns_r_verdict,
    ns_tension,
    r_tension,
)


class TestNsTension:
    def test_um_vs_planck_lt_1sigma(self):
        result = ns_tension(0.9649, 0.0042)
        assert result["tension_sigma"] < 1.0

    def test_far_ns_gives_high_tension(self):
        result = ns_tension(0.9900, 0.0042)
        assert result["tension_sigma"] > 1.0

    def test_in_window(self):
        result = ns_tension(0.9635, 0.0042)
        assert result["in_falsification_window"] is True

    def test_outside_window_below(self):
        result = ns_tension(0.950, 0.001)
        assert result["in_falsification_window"] is False

    def test_outside_window_above(self):
        result = ns_tension(0.975, 0.001)
        assert result["in_falsification_window"] is False

    @pytest.mark.parametrize("sigma", [0.010, 0.0005])
    def test_no_observational_falsification(self, sigma):
        assert ns_tension(0.950, sigma)["falsified"] is None


class TestRTension:
    @pytest.mark.parametrize("r,sigma", [
        (0.018, 0.012), (0.005, 0.001), (0.050, 0.003), (UM_R, 0.002),
    ])
    def test_comparison_is_withheld(self, r, sigma):
        result = r_tension(r, sigma)
        assert result["falsified"] is None
        assert result["falsified_too_low"] is None
        assert result["falsified_too_high"] is None
        assert result["tension_sigma"] is None

    @pytest.mark.parametrize("value,sigma", [
        (float("nan"), 0.01), (float("inf"), 0.01),
        (0.01, float("nan")), (0.01, 0), (0.01, -0.01),
    ])
    def test_invalid_inputs_rejected(self, value, sigma):
        with pytest.raises(ValueError):
            r_tension(value, sigma)


class TestJointNsRVerdict:
    @pytest.mark.parametrize("ns,ns_sigma,r,r_sigma", [
        (UM_NS, 0.002, UM_R, 0.001),
        (0.9649, 0.0042, 0.020, 0.012),
        (0.9635, 0.002, 0.005, 0.001),
        (0.950, 0.0005, UM_R, 0.001),
    ])
    def test_joint_decision_is_withheld(self, ns, ns_sigma, r, r_sigma):
        verdict = joint_ns_r_verdict(ns, ns_sigma, r, r_sigma)
        assert verdict["route"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
        assert verdict["joint_sigma"] is None
        assert verdict["claim_update_authorized"] is False

    @pytest.mark.parametrize("ns,sigma", [
        (float("nan"), 0.001), (float("inf"), 0.001),
        (0.96, float("nan")), (0.96, 0), (0.96, -0.001),
    ])
    def test_invalid_ns_rejected(self, ns, sigma):
        with pytest.raises(ValueError):
            joint_ns_r_verdict(ns, sigma, UM_R, 0.001)

    def test_result_has_required_keys(self):
        verdict = joint_ns_r_verdict(UM_NS, 0.002, UM_R, 0.001, "test", 2030)
        for key in ["experiment", "measurement", "ns_result", "r_result", "route", "action"]:
            assert key in verdict


class TestSignalEllipse:
    def test_centre_matches_um(self):
        ellipse = cmbs4_signal_ellipse()
        assert ellipse["centre_ns"] == UM_NS
        assert ellipse["centre_r"] == UM_R

    def test_1sigma_band_contains_centre(self):
        ellipse = cmbs4_signal_ellipse()
        ns_low, ns_high = ellipse["ns_1sigma_band"]
        assert ns_low <= UM_NS <= ns_high

    def test_cmbs4_sigma_matches_constants(self):
        ellipse = cmbs4_signal_ellipse()
        assert ellipse["cmbs4_ns_sigma"] == NS_SIGMA_CMBS4
        assert ellipse["cmbs4_r_sigma"] == R_SIGMA_CMBS4


class TestReadinessReport:
    def test_report_version(self):
        report = cmbs4_readiness_report()
        assert report["version"] == "v10.30"

    def test_report_has_scenarios(self):
        report = cmbs4_readiness_report()
        assert len(report["projection_scenarios"]) == 3

    def test_report_does_not_assert_falsification_conditions(self):
        report = cmbs4_readiness_report()
        assert report["falsification_conditions"] == []

    def test_current_status_is_unverified_without_fabricated_measurement(self):
        report = cmbs4_readiness_report()
        assert report["current_status"]["route"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
        assert "measurement" not in report["current_status"]

    def test_all_scenarios_withhold_verdicts(self):
        report = cmbs4_readiness_report()
        assert all(s["route"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
                   for s in report["projection_scenarios"])
