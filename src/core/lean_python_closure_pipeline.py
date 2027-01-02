# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Closure-first bidirectional Python↔Lean execution pipeline."""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict, List

from src.core.lean_python_bridge_ir import get_python_lean_bridge_contract

NO_BLOAT_THEOREM_GATE_VERSION = "NO_BLOAT_THEOREM_GATE_V1"
_ROOT = Path(__file__).resolve().parents[2]
_LEAN_ROOT = _ROOT / "lean4"


def _string_list(values: Any) -> List[str]:
    if not isinstance(values, list):
        return []
    result: List[str] = []
    for item in values:
        text = str(item or "").strip()
        if text:
            result.append(text)
    return result


def _real_lean_receipt(
    outcome: Dict[str, Any], obligation: Dict[str, Any]
) -> tuple[Dict[str, Any] | None, str]:
    """Re-run Lean on the declared source and a negative control before accepting."""
    receipt = outcome.get("lean_compiler_receipt")
    if not isinstance(receipt, dict):
        return None, "missing_real_lean_receipt"
    if str(receipt.get("compiler") or "").strip().lower() != "lean":
        return None, "receipt_does_not_name_lean_compiler"
    source_path = str(obligation.get("lean_file") or "").strip()
    if not source_path.startswith("lean4/") or not source_path.endswith(".lean"):
        return None, "obligation_has_no_in_scope_lean_source"
    source = (_ROOT / source_path).resolve()
    if not source.is_relative_to(_LEAN_ROOT.resolve()) or not source.is_file():
        return None, "declared_lean_source_missing_or_out_of_scope"
    target = str(obligation.get("lean_target") or "").strip()
    expected_target = ".".join(source.relative_to(_LEAN_ROOT).with_suffix("").parts)
    if not target or target != expected_target:
        return None, "obligation_lean_target_mismatch"
    if str(receipt.get("source_path") or "") != source_path:
        return None, "receipt_source_path_mismatch"
    source_sha256 = hashlib.sha256(source.read_bytes()).hexdigest()
    if str(receipt.get("source_sha256") or "").lower() != source_sha256:
        return None, "receipt_source_hash_mismatch"
    toolchain_file = _LEAN_ROOT / "lean-toolchain"
    if not toolchain_file.is_file():
        return None, "lean_toolchain_pin_missing"
    toolchain = toolchain_file.read_text(encoding="utf-8").strip()
    if str(receipt.get("toolchain") or "").strip() != toolchain:
        return None, "receipt_toolchain_mismatch"
    lake = shutil.which("lake")
    if lake is None:
        return None, "lake_unavailable"

    try:
        version_check = subprocess.run(
            [lake, "env", "lean", "--version"],
            cwd=_LEAN_ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=60,
        )
    except subprocess.TimeoutExpired:
        return None, "lean_version_check_timed_out"
    if version_check.returncode != 0:
        return None, "lean_version_check_failed"
    lean_version = (version_check.stdout + version_check.stderr).strip()
    pinned_version = toolchain.rsplit(":", 1)[-1].removeprefix("v")
    if pinned_version not in lean_version:
        return None, "lean_version_does_not_match_toolchain_pin"
    command = [lake, "build", target]
    try:
        checked = subprocess.run(
            command,
            cwd=_LEAN_ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        return None, "lean_project_build_timed_out"
    if checked.returncode != 0:
        return None, "lean_project_build_failed"

    negative_control = (
        "theorem um_receipt_negative_control : False := by\n"
        "  exact True.intro\n"
    )
    try:
        with tempfile.TemporaryDirectory(prefix="um-lean-negative-", dir=_LEAN_ROOT) as temp_dir:
            control_path = Path(temp_dir) / "NegativeControl.lean"
            control_path.write_text(negative_control, encoding="utf-8")
            control = subprocess.run(
                [lake, "env", "lean", str(control_path.relative_to(_LEAN_ROOT))],
                cwd=_LEAN_ROOT,
                check=False,
                capture_output=True,
                text=True,
                timeout=60,
            )
    except subprocess.TimeoutExpired:
        return None, "lean_negative_control_timed_out"
    if control.returncode == 0:
        return None, "lean_negative_control_unexpectedly_accepted"
    if "error" not in (control.stdout + control.stderr).lower():
        return None, "lean_negative_control_failed_for_unrecognized_reason"
    return (
        {
            "compiler": "lean",
            "source_path": source_path,
            "source_sha256": source_sha256,
            "toolchain": toolchain,
            "lean_version": lean_version,
            "command": ["lake", "build", target],
            "lean_build_passed": True,
            "negative_control_passed": True,
            "verified_in_process": True,
        },
        "verified",
    )


def evaluate_no_bloat_theorem_gate(candidate: Dict[str, Any]) -> Dict[str, Any]:
    """Accept theorem additions only when they retire blockers or unlock runtime capability."""
    unit_id = str(candidate.get("unit_id") or "").strip()
    retired_blockers = _string_list(candidate.get("retired_blocker_ids"))
    unlocked_capabilities = _string_list(candidate.get("unlocked_python_capabilities"))
    accepted = bool(retired_blockers or unlocked_capabilities)
    reasons = []
    if retired_blockers:
        reasons.append("retires_named_blocker_units")
    if unlocked_capabilities:
        reasons.append("unlocks_concrete_python_runtime_or_checking_capability")
    if not reasons:
        reasons.append("rejected_as_theorem_count_bloat")
    return {
        "gate_version": NO_BLOAT_THEOREM_GATE_VERSION,
        "unit_id": unit_id,
        "accepted": accepted,
        "retired_blocker_ids": retired_blockers,
        "unlocked_python_capabilities": unlocked_capabilities,
        "reasons": reasons,
    }


def emit_normalized_obligations() -> Dict[str, Any]:
    """Emit normalized formal obligations from the canonical bridge contract."""
    contract = get_python_lean_bridge_contract()
    obligations = []
    for unit in list(contract.get("formal_units") or []):
        translation_contract = dict(unit.get("translation_contract") or {})
        obligations.append(
            {
                "unit_id": str(unit.get("unit_id") or ""),
                "lane_id": str(unit.get("lane_id") or ""),
                "proof_class": str(unit.get("proof_class") or ""),
                "lean_file": str((unit.get("lean") or {}).get("file") or ""),
                "lean_target": str((unit.get("lean") or {}).get("build_target") or ""),
                "python_modules": list((unit.get("python") or {}).get("modules") or []),
                "python_tests": list((unit.get("python") or {}).get("tests") or []),
                "status_entries": list((unit.get("python") or {}).get("status_entries") or []),
                "work_queue": list(unit.get("work_queue") or []),
                "normalization_contract": dict(translation_contract.get("normalization_contract") or {}),
                "required_certificate_types": list(
                    (translation_contract.get("certificate_contract") or {}).get("required_certificate_types") or []
                ),
                "allowed_result_classes": list(translation_contract.get("allowed_result_classes") or []),
            }
        )
    return {
        "pipeline_id": "python_lean_bidirectional_execution_v1",
        "source_contract_id": str(contract.get("contract_id") or ""),
        "obligations": obligations,
        "counts": {
            "obligation_count": len(obligations),
        },
    }


def ingest_lean_outcomes(
    *,
    obligations: List[Dict[str, Any]],
    lean_outcomes: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Ingest Lean outcomes and classify per-unit closure readiness."""
    obligation_map = {str(item.get("unit_id") or ""): item for item in list(obligations or [])}
    rows = []
    for outcome in list(lean_outcomes or []):
        unit_id = str(outcome.get("unit_id") or "").strip()
        obligation = obligation_map.get(unit_id, {})
        allowed = set(_string_list(obligation.get("allowed_result_classes")))
        result_class = str(outcome.get("result_class") or "").strip()
        result_class_allowed = bool(result_class and result_class in allowed)
        returned_certificate_ids = {
            str(item.get("id") or "") for item in list(outcome.get("returned_certificate_types") or []) if isinstance(item, dict)
        }
        required_certificate_ids = {
            str(item.get("id") or "") for item in list(obligation.get("required_certificate_types") or []) if isinstance(item, dict)
        }
        required_certificates_present = required_certificate_ids <= returned_certificate_ids
        lean_receipt, lean_receipt_reason = _real_lean_receipt(outcome, obligation)
        lean_check_passed = lean_receipt is not None
        # A module build alone does not verify the required statements, axioms,
        # or their correspondence to the Python behavior.
        readiness = "LEAN_OUTCOME_BLOCKED"
        rows.append(
            {
                "unit_id": unit_id,
                "result_class": result_class,
                "result_class_allowed": result_class_allowed,
                "required_certificates_present": required_certificates_present,
                "lean_check_passed": lean_check_passed,
                "lean_receipt_present": lean_receipt is not None,
                "lean_receipt": dict(lean_receipt or {}),
                "lean_receipt_reason": lean_receipt_reason,
                "semantic_correspondence_verified": False,
                "readiness_blocker": "theorem_and_python_correspondence_not_verified",
                "readiness": readiness,
                "missing_required_certificate_ids": sorted(required_certificate_ids - returned_certificate_ids),
            }
        )
    return {
        "pipeline_id": "python_lean_bidirectional_execution_v1",
        "rows": rows,
        "summary": {
            "ready_units": sum(1 for row in rows if row.get("readiness") == "LEAN_OUTCOME_READY"),
            "blocked_units": sum(1 for row in rows if row.get("readiness") != "LEAN_OUTCOME_READY"),
        },
    }


def evaluate_closure_promotion_gate(
    *,
    unit_id: str,
    lean_row: Dict[str, Any],
    python_receipt: Dict[str, Any],
) -> Dict[str, Any]:
    """Keep promotion blocked until theorem and Python correspondence are verified."""
    retired_blockers = _string_list(python_receipt.get("retired_blocker_ids"))
    unlocked_capabilities = _string_list(python_receipt.get("unlocked_python_capabilities"))
    python_integration_proof = bool(python_receipt.get("python_integration_proof_passed"))
    tests_passed = bool(python_receipt.get("tests_passed"))
    lean_ready = False
    promoted = False
    return {
        "unit_id": str(unit_id or "").strip(),
        "lean_outcome_ready": lean_ready,
        "promotion_blocker": "theorem_and_python_correspondence_not_verified",
        "python_integration_proof_passed": python_integration_proof,
        "tests_passed": tests_passed,
        "retired_blocker_ids": retired_blockers,
        "unlocked_python_capabilities": unlocked_capabilities,
        "promotion_eligible": promoted,
        "promotion_outcome": "PROMOTED_EARNED_CLOSURE" if promoted else "BLOCKED_OR_CONDITIONAL_ONLY",
    }


__all__ = [
    "NO_BLOAT_THEOREM_GATE_VERSION",
    "emit_normalized_obligations",
    "evaluate_closure_promotion_gate",
    "evaluate_no_bloat_theorem_gate",
    "ingest_lean_outcomes",
]
