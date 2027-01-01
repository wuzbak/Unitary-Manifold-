# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Tests for Pillar 469's conditional SO routing."""
import pytest

from src.core.pillar469_so_dr1_joint_routing import (
    ACT_DR6_BOUND,
    decision_protocol,
    five_d_eft_irreducibility_proof,
    pillar_report,
    pre_so_dr1_status,
    required_um_modification,
    so_dr1_projected_sensitivity,
)


@pytest.mark.parametrize("r,sigma", [(0.021, 0.003), (0.007, 0.001), (0.015, 0.003)])
def test_scenario_routes_withhold_verdict(r, sigma):
    assert decision_protocol(r, sigma) == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'


@pytest.mark.parametrize("r,sigma", [
    (0.02, 0.0), (0.02, float('nan')), (float('inf'), 0.003), (0.02, -0.003)
])
def test_invalid_inputs_are_rejected(r, sigma):
    with pytest.raises(ValueError):
        decision_protocol(r, sigma)


def test_no_observational_act_bound_or_falsification():
    assert ACT_DR6_BOUND == {'upper': None, 'confidence': None}
    status = pre_so_dr1_status()
    assert status['current_observation'] is None
    assert status['verdict'] == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
    assert status['falsified'] is None


def test_sensitivity_is_a_scenario_not_an_instrument_forecast():
    result = so_dr1_projected_sensitivity()
    assert result['status'] == 'HISTORICAL_SCENARIO_ONLY'
    assert result['sigma_r'] is None and result['expected_date'] is None
    assert result['historical_scenario_sigma_r'] == pytest.approx(0.003)


def test_no_claimed_irreducibility_or_necessary_modification():
    result = five_d_eft_irreducibility_proof()
    assert result['architecture_limit'] is None
    assert result['minimal_r_in_5d'] is None
    assert result['required_fractional_suppression'] is None
    assert result['historical_scenario_fractional_suppression'] == pytest.approx((0.0315 - 0.016) / 0.0315)
    assert 'No architectural necessity' in required_um_modification()['conclusion']


def test_report_preserves_unverified_status():
    result = pillar_report()
    assert result['pillar'] == 469
    assert result['status'] == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
    assert result['irreducibility_proof']['architecture_limit'] is None
