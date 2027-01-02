# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson

from __future__ import annotations

import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "9-INFRASTRUCTURE" / "generate_divergence_ledger.py"
SPEC = importlib.util.spec_from_file_location("generate_divergence_ledger", SCRIPT)
assert SPEC and SPEC.loader
ledger_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ledger_module)


def test_divergence_ledger_builds_valid_inventory() -> None:
    data = ledger_module.build_divergence_ledger()
    assert ledger_module.validate_divergence_ledger(data) == []
    assert data["surfaces"]["repository"]["tracked_files"] > 0
    hf = data["surfaces"]["huggingface_code"]
    assert hf["application_directories"] == len(hf["application_source_dirs"])
    assert "az-portal" in {row["name"] for row in hf["space_metadata_directories"]}
    assert "um-knowledge-dataset" in hf["dataset_directories"]
    assert hf["local_readme_declared_live_space_count"] is None
    assert "not a live" in hf["scope"]
    assert data["surfaces"]["webspace_snapshot"]["live_surface"] == "NOT_CURRENTLY_VERIFIED"


def test_checked_in_divergence_ledger_matches_generator() -> None:
    output = ROOT / "9-INFRASTRUCTURE" / "divergence_ledger.json"
    checked = json.loads(output.read_text(encoding="utf-8"))
    assert checked["schema"] == "axiomzero.divergence-ledger/v1"
    assert ledger_module.validate_divergence_ledger(checked) == []
    generated = ledger_module.build_divergence_ledger()
    assert ledger_module._comparable(checked) == ledger_module._comparable(generated)
