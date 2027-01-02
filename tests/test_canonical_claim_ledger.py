# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson

from src.infrastructure.canonical_claim_ledger import claim_by_id, load_claim_ledger, validate_claim_ledger


def test_focused_claim_ledger_has_valid_evidence_and_links() -> None:
    ledger = load_claim_ledger()
    assert ledger["coverage"].startswith("Focused")
    assert validate_claim_ledger() == []


def test_bare_r_baseline_is_preserved_and_observational_comparison_is_unverified() -> None:
    current = claim_by_id("UM-R-BRAID-Q18")
    historical = claim_by_id("UM-R-BARE-Q18")
    assert current is not None and historical is not None
    assert current["status"] == "OBSERVATIONAL_COMPARISON_UNVERIFIED"
    assert historical["status"] == "REFERENCE_BASELINE"
    references = current["external_references"]
    assert any("2110.00483" in reference["url"] for reference in references)
    assert any("2403.05702" in reference["url"] for reference in references)
