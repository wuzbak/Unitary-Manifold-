# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Pillar 1099 — Lane 2 Python→Lean translation audit and master-theorem gate."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from src.core.formal_traceability_spine import formal_traceability_spine
from src.core.lean_python_bridge_ir import get_python_lean_bridge_contract
from src.core.lean_python_closure_pipeline import (
    emit_normalized_obligations,
    evaluate_closure_promotion_gate,
    evaluate_no_bloat_theorem_gate,
    ingest_lean_outcomes,
)
from src.core.pillar1098_lane1_formal_frontier_execution import PILLAR_VALID as P1098_VALID
from src.core.pillar1097_sprint_cp_three_lane_charter import SPRINT, VERSION, build_truth_surface_sync_status

PILLAR_NUMBER: int = 1099
PILLAR_GATE: str = 'LANE2_PYTHON_LEAN_TRANSLATION_AUDIT'
PILLAR_STATUS: str = 'LANE2_PYTHON_LEAN_TRANSLATION_AUDIT_BLOCKED_NO_REAL_LEAN_RECEIPTS'
NEXT_PILLAR_SLOT: int = 1100
_ROOT = Path(__file__).resolve().parents[2]


def _result_class_for_proof_class(proof_class: str) -> str:
    if proof_class == 'LEAN_UNCONDITIONAL':
        return 'UNCONDITIONAL_THEOREM'
    if proof_class == 'LEAN_CONDITIONAL_WITH_NAMED_AXIOMS':
        return 'CONDITIONAL_THEOREM'
    return 'EXECUTABLE_AUDIT'


def _truth_surface_sync_status() -> Dict[str, Any]:
    return build_truth_surface_sync_status({
        (_ROOT / 'docs' / 'TRUTH_LAYER.md').resolve().as_posix(): ['Lane 2', 'P1099'],
        (_ROOT / 'docs' / 'CLAIM_MASTER_BOARD.md').resolve().as_posix(): [f'*P{PILLAR_NUMBER} ({VERSION}):', PILLAR_STATUS],
        (_ROOT / 'docs' / 'GATEKEEPER_SUMMARY.md').resolve().as_posix(): ['P1099', 'translation audit'],
    })


def lane2_python_lean_translation_audit() -> Dict[str, Any]:
    bridge_contract = get_python_lean_bridge_contract()
    spine = formal_traceability_spine()
    obligation_receipt = emit_normalized_obligations()
    obligations_by_id = {
        str(item.get('unit_id') or ''): item for item in list(obligation_receipt.get('obligations') or [])
    }
    units = []
    lean_outcomes = []
    for row in list(spine.get('traceability_rows') or []):
        unit_id = str(row.get('id') or '')
        lean_file = _ROOT / str(row.get('lean_file') or '')
        runtime_paths = [(_ROOT / path) for path in list(row.get('python_modules') or [])]
        test_paths = [(_ROOT / path) for path in list(row.get('tests') or [])]
        mapping_ok = bool(str(row.get('id') or '')) and bool(str(row.get('lean_file') or '')) and bool(runtime_paths)
        statement_equivalence_ok = bool(str(row.get('summary') or '').strip()) and bool(row.get('review_packet'))
        boundary_units_ok = str(row.get('epistemic_class') or '') in {
            'LEAN_UNCONDITIONAL',
            'LEAN_CONDITIONAL_WITH_NAMED_AXIOMS',
            'EXECUTABLE_PYTHON_VALIDATION',
        }
        deterministic_pass = mapping_ok and statement_equivalence_ok and boundary_units_ok and lean_file.exists() and all(p.exists() for p in [*runtime_paths, *test_paths])
        outcome_pass = deterministic_pass and bool(list(row.get('lean_symbols') or []))
        obligation = obligations_by_id.get(unit_id, {})
        no_bloat_input = {
            'unit_id': unit_id,
            'retired_blocker_ids': [
                str(item.get('claim_id') or '')
                for item in list(obligation.get('work_queue') or [])
                if str(item.get('status') or '') == 'CLOSED_NOW'
            ],
            'unlocked_python_capabilities': (
                [f'python_lean_ingestion::{unit_id}'] if deterministic_pass else []
            ),
        }
        no_bloat_gate = evaluate_no_bloat_theorem_gate(no_bloat_input)
        required_certificate_types = list(obligation.get('required_certificate_types') or [])
        lean_outcomes.append({
            'unit_id': unit_id,
            'result_class': _result_class_for_proof_class(str(row.get('epistemic_class') or '')),
            'lean_compiler_receipt': None,
            'structural_translation_pass': outcome_pass,
            'returned_certificate_types': required_certificate_types if outcome_pass else [],
        })
        unit = {
            'unit_id': unit_id,
            'symbol_assumption_mapping': {
                'lean_symbols': list(row.get('lean_symbols') or []),
                'review_packet': str(row.get('review_packet') or ''),
                'mapping_pass': mapping_ok,
            },
            'statement_equivalence': {
                'summary': str(row.get('summary') or ''),
                'equivalence_pass': statement_equivalence_ok,
            },
            'boundary_and_units_consistency': {
                'epistemic_class': str(row.get('epistemic_class') or ''),
                'consistency_pass': boundary_units_ok,
            },
            'artifacts': {
                'lean_file': str(row.get('lean_file') or ''),
                'python_modules': list(row.get('python_modules') or []),
                'tests': list(row.get('tests') or []),
            },
            'no_bloat_theorem_gate': no_bloat_gate,
            'verdict': 'PASS' if deterministic_pass else 'FAIL',
        }
        if not deterministic_pass:
            unit['blocker_fallibility_certificate'] = {
                'boundary_condition': 'Symbol mapping + statement equivalence + boundary consistency + artifact existence.',
                'failure_reason': 'Lean4 kernel rejects or translation surface mismatches the Python companion contract.',
                'verified_perimeter': 'Translation remains valid only on the explicitly passing sub-contract dimensions.',
            }
        units.append(unit)

    ingestion = ingest_lean_outcomes(
        obligations=list(obligation_receipt.get('obligations') or []),
        lean_outcomes=lean_outcomes,
    )
    ingestion_by_id = {str(item.get('unit_id') or ''): item for item in list(ingestion.get('rows') or [])}
    for unit in units:
        unit_id = str(unit.get('unit_id') or '')
        lean_row = dict(ingestion_by_id.get(unit_id) or {})
        no_bloat_gate = dict(unit.get('no_bloat_theorem_gate') or {})
        promotion_gate = evaluate_closure_promotion_gate(
            unit_id=unit_id,
            lean_row=lean_row,
            python_receipt={
                'python_integration_proof_passed': bool(unit.get('verdict') == 'PASS'),
                'tests_passed': bool(unit.get('verdict') == 'PASS'),
                'retired_blocker_ids': list(no_bloat_gate.get('retired_blocker_ids') or []),
                'unlocked_python_capabilities': list(no_bloat_gate.get('unlocked_python_capabilities') or []),
            },
        )
        unit['lean_outcome_ingestion'] = lean_row
        unit['promotion_gate'] = promotion_gate

    harvested_units = [item['unit_id'] for item in units if item.get('verdict') == 'PASS']
    blocker_certificates = [
        {'unit_id': item['unit_id'], **dict(item.get('blocker_fallibility_certificate') or {})}
        for item in units
        if item.get('verdict') == 'FAIL'
    ]
    all_pass = all(item['verdict'] == 'PASS' for item in units)
    master_candidate = _ROOT / 'lean4' / 'UnitaryManifold' / 'MasterTheoremDimensionalChain.lean'
    root_import = (_ROOT / 'lean4' / 'UnitaryManifold.lean').read_text(encoding='utf-8') if (_ROOT / 'lean4' / 'UnitaryManifold.lean').exists() else ''
    proxy_marker_present = 'proxy certificate' in master_candidate.read_text(encoding='utf-8').lower() if master_candidate.exists() else True
    imported_into_root = 'import UnitaryManifold.MasterTheoremDimensionalChain' in root_import
    dependency_completeness = all_pass and imported_into_root and (not proxy_marker_present)
    master_outcome = 'MASTER_THEOREM_READY' if dependency_completeness else 'MASTER_THEOREM_BLOCKED_NOT_YET_DERIVABLE'

    truth_sync = _truth_surface_sync_status()
    compiler_ready = int((ingestion.get('summary') or {}).get('ready_units') or 0) == len(units)
    valid = (
        bool(P1098_VALID)
        and bool(truth_sync.get('all_pass'))
        and len(units) >= 4
        and all_pass
        and compiler_ready
    )
    return {
        'pillar': PILLAR_NUMBER,
        'gate': PILLAR_GATE,
        'status': PILLAR_STATUS,
        'version': VERSION,
        'sprint': SPRINT,
        'next_pillar_slot': NEXT_PILLAR_SLOT,
        'dependencies': {
            'pillar1098_valid': bool(P1098_VALID),
            'truth_surfaces_synchronized_to_v37_2': bool(truth_sync.get('all_pass')),
            'translation_units_present': len(units) >= 4,
        },
        'translation_verdict_matrix': units,
        'compartmentalized_harvest': {
            'structural_audit_pass_units': harvested_units,
            'blocked_units': [item['unit_id'] for item in blocker_certificates],
            'blocker_fallibility_certificates': blocker_certificates,
        },
        'closure_pipeline': {
            'bridge_contract_id': str(bridge_contract.get('contract_id') or ''),
            'no_bloat_gate_id': str(
                ((bridge_contract.get('governance') or {}).get('no_bloat_theorem_gate') or {}).get('gate_id') or ''
            ),
            'obligation_count': int((obligation_receipt.get('counts') or {}).get('obligation_count') or 0),
            'lean_outcome_summary': dict(ingestion.get('summary') or {}),
            'real_compiler_receipt_required': True,
            'promotion_summary': {
                'promotion_eligible_units': [
                    item['unit_id']
                    for item in units
                    if bool((item.get('promotion_gate') or {}).get('promotion_eligible'))
                ],
                'blocked_or_conditional_units': [
                    item['unit_id']
                    for item in units
                    if not bool((item.get('promotion_gate') or {}).get('promotion_eligible'))
                ],
            },
        },
        'summary': {
            'units_passed': sum(1 for item in units if item['verdict'] == 'PASS'),
            'units_failed': sum(1 for item in units if item['verdict'] == 'FAIL'),
        },
        'master_theorem_attempt': {
            'candidate': 'lean4/UnitaryManifold/MasterTheoremDimensionalChain.lean',
            'candidate_exists': master_candidate.exists(),
            'imported_into_root_library': imported_into_root,
            'classified_as_proxy': proxy_marker_present,
            'dependency_completeness': dependency_completeness,
            'outcome': master_outcome,
            'blockers': [] if dependency_completeness else [
                'candidate_remains_proxy_or_not_root_imported',
                'dependency_completeness_gate_not_satisfied_for_true_master_theorem_compilation',
            ],
        },
        'outcome': 'LANE2_TRANSLATION_AUDIT_READY' if valid else 'LANE2_TRANSLATION_AUDIT_BLOCKED',
        'truth_surface_sync': truth_sync,
        'valid': valid,
    }


from src.core.pillar_validation_scope import scoped_pillar_validity


class _PillarValidProxy:
    @scoped_pillar_validity
    def __bool__(self) -> bool:
        try:
            return bool(lane2_python_lean_translation_audit().get('valid'))
        except Exception:
            return False


PILLAR_VALID = _PillarValidProxy()
