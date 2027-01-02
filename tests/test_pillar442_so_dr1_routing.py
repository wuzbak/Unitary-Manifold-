# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Tests for Pillar 442 — Simons Observatory DR1 Routing."""
import pytest
from src.core.pillar442_so_dr1_routing import (
    PILLAR_STATUS, VERSION, UM_PREDICTION, SO_SPECS, PREREGISTRATION_HASH,
    so_dr1_route, so_dr1_sensitivity_projection, so_dr1_report,
    rehearsal_drill, run_all_rehearsal_drills, R_BRAIDED, K_CS, N_W,
)


class TestPillarMetadata:
    def test_status_string(self):
        assert PILLAR_STATUS == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'

    def test_version(self):
        assert VERSION == 'v13.8'

    def test_r_braided(self):
        assert abs(R_BRAIDED - 0.0315) < 1e-3

    def test_k_cs(self):
        assert K_CS == 74

    def test_n_w(self):
        assert N_W == 5

    def test_hash_sha256(self):
        assert len(PREREGISTRATION_HASH) == 64

    def test_um_prediction_r(self):
        assert 'r_braided' in UM_PREDICTION or 'r_canonical' in UM_PREDICTION


class TestRoutingLogic:
    @pytest.mark.parametrize("r,sigma,upper", [
        (0.0315, 0.003, False),
        (0.007, 0.002, False),
        (0.010, 0.0, True),
        (-0.002, 0.001, False),
    ])
    def test_routes_withhold_verdict(self, r, sigma, upper):
        result = so_dr1_route(r, sigma, upper)
        assert result['label'] == 'NOT_ASSESSED'
        assert result['verdict'] == 'OBSERVATIONAL_COMPARISON_UNVERIFIED'
        assert result['upper_limit_only'] is upper
        assert result['sigma_detection'] is None
        assert result['deviation_from_um'] is None

    def test_upper_limit_zero_sigma(self):
        # Upper limit mode: r=0 means upper limit only
        with pytest.raises(ValueError):
            so_dr1_route(0.0, 0.0)

    @pytest.mark.parametrize("r,sigma,upper", [
        (float('nan'), 0.003, False),
        (0.01, float('inf'), False),
        (0.01, -0.003, True),
        (-0.01, 0.003, True),
        (0.01, True, False),
        (0.01, 0.003, 1),
    ])
    def test_invalid_inputs_rejected(self, r, sigma, upper):
        with pytest.raises(ValueError):
            so_dr1_route(r, sigma, upper)

    def test_result_has_preregistration_hash(self):
        result = so_dr1_route(0.0315, 0.003)
        assert result['hash_scope'] == 'HISTORICAL_LOCAL_PAYLOAD_ONLY'
        assert result['preregistration_hash'] == PREREGISTRATION_HASH

    def test_tension_scenario(self):
        # Measured value far from UM prediction
        result = so_dr1_route(0.015, 0.002)
        assert 'verdict' in result


class TestSensitivityProjection:
    def test_has_year1_and_5year(self):
        r = so_dr1_sensitivity_projection()
        assert 'year1' in r
        assert '5year' in r

    def test_year1_has_sigma_r(self):
        r = so_dr1_sensitivity_projection()
        assert 'sigma_r' in r['year1']

    def test_5year_sigma_smaller(self):
        r = so_dr1_sensitivity_projection()
        assert r['5year']['sigma_r'] < r['year1']['sigma_r']

    def test_scenario_ratios_are_not_forecasts(self):
        r = so_dr1_sensitivity_projection()
        assert r['5year']['status'] == 'HISTORICAL_SCENARIO_ONLY'
        assert r['5year']['will_detect_5sigma'] is None
        assert r['falsification']['so_5year_can_falsify'] is None

    def test_rehearsals_cover_upper_limit_without_claim_updates(self):
        results = run_all_rehearsal_drills()
        assert results['all_drills_pass']
        assert results['scenarios']['F']['upper_limit_only']
        assert all(item['label'] == 'NOT_ASSESSED' for item in results['scenarios'].values())


class TestReport:
    def test_report_pillar(self):
        r = so_dr1_report()
        assert 'pillar' in r or 'status' in r

    def test_report_dict(self):
        r = so_dr1_report()
        assert isinstance(r, dict)
