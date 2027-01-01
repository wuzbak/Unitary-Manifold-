# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Tests for Pillar 764: CMB-S4/SO Decision Readiness."""
import pytest
from src.core.pillar764_cmb_s4_simons_decision_readiness import (
    cmb_s4_simons_readiness, r_discrimination_power, ns_discrimination_power,
    verdict_routing, R_UM, NS_UM, SIGMA_R_S4, PILLAR, STATUS, TEST_EXPECTATIONS,
)


class TestScalars:
    def test_pillar(self): assert PILLAR == 764
    def test_status(self): assert STATUS == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
    def test_r_um_range(self): assert 0.030 < R_UM < 0.035
    def test_ns_um_range(self): assert 0.960 < NS_UM < 0.967
    def test_no_toe_score(self): import src.core.pillar764_cmb_s4_simons_decision_readiness as m; assert not hasattr(m, 'toe_score')


class TestDiscrimination:
    def test_r_disc_is_scenario_only(self):
        d = r_discrimination_power()
        assert d['scenario_ratio_s4'] == pytest.approx(R_UM / SIGMA_R_S4)
        assert d['discrimination_sigma_s4'] is None
        assert d['decision_grade_s4'] is False
        assert d['decision_grade_so'] is False

    def test_ns_comparisons_are_unassessed(self):
        n = ns_discrimination_power()
        assert n['scenario_offset_planck_units'] == pytest.approx(1 / 3)
        assert n['tension_s4_sigma'] is None
        assert n['compatible_1sigma_planck'] is None
        assert n['compatible_1sigma_s4'] is None


class TestVerdictRouting:
    @pytest.mark.parametrize('measured', [R_UM, 0.005, 0.050, -0.01])
    def test_verdict_is_withheld(self, measured):
        assert verdict_routing(measured, SIGMA_R_S4) == STATUS

    @pytest.mark.parametrize('measured,error', [
        (float('nan'), 0.003), (float('inf'), 0.003), (True, 0.003),
        (0.03, 0), (0.03, -0.003), (0.03, float('nan')), (0.03, True),
    ])
    def test_invalid_input_rejected(self, measured, error):
        with pytest.raises(ValueError):
            verdict_routing(measured, error)


class TestMasterResult:
    @pytest.fixture(scope='class')
    def result(self):
        return cmb_s4_simons_readiness()

    def test_pillar_field(self, result): assert result['pillar'] == 764
    def test_four_branches_withheld(self, result):
        assert len(result['verdict_branches']) == 4
        assert all(branch['verdict'] is None for branch in result['verdict_branches'].values())
    def test_self_verdict_withheld(self, result): assert result['um_self_verdict'] == STATUS
    def test_cmb_s4_not_decision_grade(self, result):
        assert result['experiments']['CMB-S4']['decision_grade'] is False
        assert result['claim_update_authorized'] is False
        assert result['decision_window'] is None
    def test_no_forbidden(self, result): assert 'toe_score' not in result
    def test_required_keys(self, result):
        for k in TEST_EXPECTATIONS['required_keys']:
            assert k in result


class TestSymbols:
    def test_all_symbols(self):
        import src.core.pillar764_cmb_s4_simons_decision_readiness as m
        for s in TEST_EXPECTATIONS['required_symbols']:
            assert hasattr(m, s)
