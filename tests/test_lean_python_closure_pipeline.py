# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson

import hashlib
from pathlib import Path

from src.core import lean_python_closure_pipeline as closure_pipeline
from src.core.lean_python_closure_pipeline import (
    emit_normalized_obligations,
    evaluate_closure_promotion_gate,
    evaluate_no_bloat_theorem_gate,
    ingest_lean_outcomes,
)


def test_no_bloat_gate_rejects_theorem_only_growth() -> None:
    verdict = evaluate_no_bloat_theorem_gate(
        {
            "unit_id": "ACTION_TO_EVOLUTION_BOUNDARY",
            "retired_blocker_ids": [],
            "unlocked_python_capabilities": [],
        }
    )
    assert verdict["accepted"] is False
    assert "rejected_as_theorem_count_bloat" in verdict["reasons"]


def test_no_bloat_gate_accepts_real_progress() -> None:
    verdict = evaluate_no_bloat_theorem_gate(
        {
            "unit_id": "ACTION_TO_EVOLUTION_BOUNDARY",
            "retired_blocker_ids": ["A2E_ACTION_FUNCTIONAL"],
            "unlocked_python_capabilities": ["typed_runtime_gate_ingestion"],
        }
    )
    assert verdict["accepted"] is True
    assert "retires_named_blocker_units" in verdict["reasons"]


def test_structural_kernel_verdict_is_never_a_real_lean_receipt() -> None:
    obligations_receipt = emit_normalized_obligations()
    action_unit = next(
        item
        for item in obligations_receipt["obligations"]
        if item["unit_id"] == "ACTION_TO_EVOLUTION_BOUNDARY"
    )
    result = ingest_lean_outcomes(
        obligations=[action_unit],
        lean_outcomes=[
            {
                "unit_id": "ACTION_TO_EVOLUTION_BOUNDARY",
                "result_class": "EXECUTABLE_AUDIT",
                "lean_check_passed": True,
                "returned_certificate_types": list(action_unit["required_certificate_types"]),
            }
        ],
    )
    row = result["rows"][0]
    assert row["lean_receipt_present"] is False
    assert row["lean_check_passed"] is False
    assert row["readiness"] == "LEAN_OUTCOME_BLOCKED"


def test_unverified_receipt_does_not_allow_promotion(monkeypatch) -> None:
    obligations_receipt = emit_normalized_obligations()
    obligations = list(obligations_receipt["obligations"])
    action_unit = next(item for item in obligations if item["unit_id"] == "ACTION_TO_EVOLUTION_BOUNDARY")
    lean_source = Path(closure_pipeline._ROOT / action_unit["lean_file"])
    monkeypatch.setattr(closure_pipeline.shutil, "which", lambda _command: None)
    lean_rows = ingest_lean_outcomes(
        obligations=[action_unit],
        lean_outcomes=[
            {
                "unit_id": "ACTION_TO_EVOLUTION_BOUNDARY",
                "result_class": "EXECUTABLE_AUDIT",
                "lean_compiler_receipt": {
                    "compiler": "lean",
                    "source_path": action_unit["lean_file"],
                    "source_sha256": hashlib.sha256(lean_source.read_bytes()).hexdigest(),
                    "toolchain": "leanprover/lean4:v4.22.0-rc2",
                    "lean_check_passed": True,
                    "negative_control_passed": True,
                },
                "returned_certificate_types": list(action_unit["required_certificate_types"]),
            }
        ],
    )["rows"]
    assert len(lean_rows) == 1
    assert lean_rows[0]["readiness"] == "LEAN_OUTCOME_BLOCKED"
    assert lean_rows[0]["lean_receipt_reason"] == "lake_unavailable"
    promotion = evaluate_closure_promotion_gate(
        unit_id="ACTION_TO_EVOLUTION_BOUNDARY",
        lean_row=lean_rows[0],
        python_receipt={
            "python_integration_proof_passed": True,
            "tests_passed": True,
            "retired_blocker_ids": ["A2E_ACTION_FUNCTIONAL"],
            "unlocked_python_capabilities": [],
        },
    )
    assert promotion["promotion_eligible"] is False
    assert promotion["promotion_outcome"] == "BLOCKED_OR_CONDITIONAL_ONLY"


def test_module_build_alone_cannot_establish_correspondence(monkeypatch) -> None:
    action_unit = next(
        item for item in emit_normalized_obligations()["obligations"]
        if item["unit_id"] == "ACTION_TO_EVOLUTION_BOUNDARY"
    )
    monkeypatch.setattr(closure_pipeline, "_real_lean_receipt", lambda *_: ({"lean_build_passed": True}, "verified"))
    row = ingest_lean_outcomes(
        obligations=[action_unit],
        lean_outcomes=[{
            "unit_id": action_unit["unit_id"],
            "result_class": "EXECUTABLE_AUDIT",
            "returned_certificate_types": action_unit["required_certificate_types"],
        }],
    )["rows"][0]
    assert row["lean_check_passed"] is True
    assert row["semantic_correspondence_verified"] is False
    assert row["readiness"] == "LEAN_OUTCOME_BLOCKED"


def test_caller_supplied_ready_label_cannot_promote() -> None:
    promotion = evaluate_closure_promotion_gate(
        unit_id="ACTION_TO_EVOLUTION_BOUNDARY",
        lean_row={"readiness": "LEAN_OUTCOME_READY"},
        python_receipt={
            "python_integration_proof_passed": True,
            "tests_passed": True,
            "retired_blocker_ids": ["A2E_ACTION_FUNCTIONAL"],
        },
    )
    assert promotion["promotion_eligible"] is False
    assert promotion["promotion_blocker"] == "theorem_and_python_correspondence_not_verified"
