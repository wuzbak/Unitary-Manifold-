# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""tests/test_pillar366_bayesian_model_comparison.py"""
from __future__ import annotations
import math
import pytest
from src.core.pillar366_bayesian_model_comparison import (
    PILLAR_NUMBER, PILLAR_STATUS, ADJACENCY_TRACK_LABEL,
    OCCAM_FACTOR_NATS, PARAMETER_TABLE, EXTERNAL_COMPARATOR_AUDIT,
    separation_guard, gaussian_log_likelihood_ratio,
    compute_all_tensions, total_likelihood_penalty, net_bayesian_advantage,
    bayesian_model_comparison, pillar366_summary,
)


class TestConstants:
    def test_pillar_number(self): assert PILLAR_NUMBER == 366
    def test_status(self): assert PILLAR_STATUS == "CONDITIONAL_MATH_ONLY"
    def test_adjacency(self): assert ADJACENCY_TRACK_LABEL == "HARDGATE_ADJACENT"
    def test_occam_factor(self): assert abs(OCCAM_FACTOR_NATS - 136.0) < 1.0
    def test_parameter_table_nonempty(self): assert len(PARAMETER_TABLE) >= 5


class TestGaussianLogLikelihood:
    def test_perfect_fit(self):
        delta_ll = gaussian_log_likelihood_ratio(1.0, 1.0, 0.1)
        assert delta_ll == 0.0

    def test_one_sigma_tension(self):
        delta_ll = gaussian_log_likelihood_ratio(1.1, 1.0, 0.1)
        assert abs(delta_ll - (-0.5)) < 1e-10

    def test_two_sigma_penalty(self):
        delta_ll = gaussian_log_likelihood_ratio(1.2, 1.0, 0.1)
        assert abs(delta_ll - (-2.0)) < 1e-10

    def test_negative_for_tension(self):
        delta_ll = gaussian_log_likelihood_ratio(2.0, 1.0, 0.1)
        assert delta_ll < 0

    def test_zero_sigma_fails_closed(self):
        with pytest.raises(ValueError, match="sigma"):
            gaussian_log_likelihood_ratio(1.0, 2.0, 0.0)

    @pytest.mark.parametrize("value", [float("nan"), float("inf"), -float("inf")])
    def test_nonfinite_inputs_fail_closed(self, value):
        with pytest.raises(ValueError):
            gaussian_log_likelihood_ratio(1.0, value, 0.1)

    def test_boolean_input_fails_closed(self):
        with pytest.raises(TypeError):
            gaussian_log_likelihood_ratio(True, 1.0, 0.1)

    def test_unaudited_comparator_sigma_fails_closed(self):
        with pytest.raises(ValueError, match="audited"):
            gaussian_log_likelihood_ratio(1.0, 1.0, 0.1, lcdm_sigma=0.2)


class TestComputeAllTensions:
    def test_returns_list(self): assert isinstance(compute_all_tensions(), list)
    def test_same_length_as_table(self):
        assert len(compute_all_tensions()) == len(PARAMETER_TABLE)
    def test_each_has_tension(self):
        for t in compute_all_tensions():
            assert "tension_sigma" in t
    def test_each_has_delta_ll(self):
        for t in compute_all_tensions():
            assert "delta_ln_L" in t
    def test_tensions_non_negative(self):
        for t in compute_all_tensions():
            if t["tension_sigma"] is not None:
                assert t["tension_sigma"] >= 0

    def test_act_dr6_is_excluded_without_assumed_tension(self):
        act = next(t for t in compute_all_tensions() if t["name"] == "r (ACT DR6)")
        assert act["computation_status"] == "EXCLUDED_UNAUDITED_OBSERVATION"
        assert act["tension_sigma"] is None
        assert act["delta_ln_L"] is None
        assert act["measured"] is None and act["sigma"] is None
        assert act["observational_status"] == "UNSUPPORTED_SCENARIO_VALUE"

    def test_bicep_upper_bound_is_excluded(self):
        bk = next(
            t for t in compute_all_tensions()
            if t["name"] == "r (BICEP/Keck BK18)"
        )
        assert bk["computation_status"] == "EXCLUDED_UPPER_BOUND"
        assert bk["measured"] is None and bk["sigma"] is None
        assert bk["delta_ln_L"] is None

    def test_birefringence_gap_is_not_labeled_consistent(self):
        beta = next(t for t in compute_all_tensions() if t["name"] == "beta_birefringence")
        assert beta["status"] == "PREDICTION_CONFLICT_UNRESOLVED"
        assert beta["computation_status"] == "EXCLUDED_CONFLICTING_PREDICTION"
        assert beta["um_pred"] is None and beta["tension_sigma"] is None


class TestLikelihoodPenalty:
    def test_negative(self):
        # Tensions always give negative delta_ln_L
        assert total_likelihood_penalty() <= 0

    def test_finite(self):
        assert math.isfinite(total_likelihood_penalty())


class TestNetBayesianAdvantage:
    def test_fails_closed_without_model_evidence(self):
        with pytest.raises(RuntimeError, match="Bayesian model evidence"):
            net_bayesian_advantage()


class TestBayesianModelComparison:
    def test_returns_dict(self): assert isinstance(bayesian_model_comparison(), dict)
    def test_pillar_366(self): assert bayesian_model_comparison()["pillar"] == 366
    def test_no_unsupported_um_preference(self):
        result = bayesian_model_comparison()
        assert result["um_preferred"] is None
        assert result["posterior_status"] == "NOT_COMPUTED"
        assert result["bayes_factor_status"] == "NOT_COMPUTED"
        assert result["model_evidence_status"] == "NOT_ESTABLISHED"
        assert result["net_bayesian_advantage_nats"] is None
    def test_n_parameters(self):
        result = bayesian_model_comparison()
        assert result["n_parameters"] == len(PARAMETER_TABLE)
    def test_verdict_present(self): assert "verdict" in bayesian_model_comparison()
    def test_honest_caveat(self): assert "honest_caveat" in bayesian_model_comparison()
    def test_tensor_audit_is_not_reported_as_high_tension(self):
        result = bayesian_model_comparison()
        act = next(
            t for t in result["parameter_tensions"]
            if t["name"] == "r (ACT DR6)"
        )
        assert act["status"] == "UNVERIFIED_SCENARIO"
        assert act["computation_status"] == "EXCLUDED_UNAUDITED_OBSERVATION"


class TestSummary:
    def test_pillar_366(self): assert pillar366_summary()["pillar"] == 366
    def test_summary_does_not_claim_preference(self):
        assert pillar366_summary()["um_preferred"] is None
        assert "NOT_COMPUTED" == pillar366_summary()["bayes_factor_status"]


class TestSeparationGuard:
    def test_returns_string(self): assert isinstance(separation_guard(), str)
    def test_hardgate_adjacent(self): assert "HARDGATE_ADJACENT" in separation_guard()


class TestExternalComparatorAudit:
    def test_act_is_not_assigned_a_limit_as_likelihood(self):
        act = EXTERNAL_COMPARATOR_AUDIT["ACT DR6"]
        assert act["comparability"] == "NOT_AUDITED"
        assert act["r_limit"] is None

    def test_bk_xiii_remains_unmatched(self):
        bk = EXTERNAL_COMPARATOR_AUDIT["BK XIII"]
        assert bk["r_limit"] == 0.036
        assert bk["comparability"] == "NOT_AUDITED"
