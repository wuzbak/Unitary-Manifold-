# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson

from src.core.pillar1099_lane2_python_lean_translation_audit import (
    NEXT_PILLAR_SLOT,
    PILLAR_GATE,
    PILLAR_NUMBER,
    PILLAR_STATUS,
    lane2_python_lean_translation_audit,
)


def test_identity() -> None:
    assert PILLAR_NUMBER == 1099
    assert PILLAR_GATE == 'LANE2_PYTHON_LEAN_TRANSLATION_AUDIT'
    assert PILLAR_STATUS == 'LANE2_PYTHON_LEAN_TRANSLATION_AUDIT_BLOCKED_NO_REAL_LEAN_RECEIPTS'
    assert NEXT_PILLAR_SLOT == 1100


def test_lane2_translation_contract() -> None:
    report = lane2_python_lean_translation_audit()
    assert report['outcome'] in {'LANE2_TRANSLATION_AUDIT_READY', 'LANE2_TRANSLATION_AUDIT_BLOCKED'}
    assert len(report['translation_verdict_matrix']) >= 4
    assert report['master_theorem_attempt']['outcome'] in {
        'MASTER_THEOREM_READY',
        'MASTER_THEOREM_BLOCKED_NOT_YET_DERIVABLE',
    }
    assert report['summary']['units_passed'] + report['summary']['units_failed'] == len(report['translation_verdict_matrix'])
    assert 'compartmentalized_harvest' in report
    assert 'structural_audit_pass_units' in report['compartmentalized_harvest']
    assert 'promoted_units' not in report['compartmentalized_harvest']
    assert isinstance(report['compartmentalized_harvest']['blocker_fallibility_certificates'], list)
    assert report['closure_pipeline']['real_compiler_receipt_required'] is True
    assert report['outcome'] == 'LANE2_TRANSLATION_AUDIT_BLOCKED'
    assert report['valid'] is False
    assert report['closure_pipeline']['no_bloat_gate_id'] == 'NO_BLOAT_THEOREM_GATE_V1'
    assert report['closure_pipeline']['obligation_count'] >= len(report['translation_verdict_matrix'])
    assert all('no_bloat_theorem_gate' in row for row in report['translation_verdict_matrix'])
    assert all('lean_outcome_ingestion' in row for row in report['translation_verdict_matrix'])
    assert all('promotion_gate' in row for row in report['translation_verdict_matrix'])
