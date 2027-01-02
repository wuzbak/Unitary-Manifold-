# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Load and validate the focused machine-readable claim ledger."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
LEDGER_PATH = ROOT / "9-INFRASTRUCTURE" / "provenance" / "canonical_claim_ledger.json"
SCHEMA = "axiomzero.canonical-claim-ledger/v1"
REQUIRED_FIELDS = {
    "id",
    "statement",
    "class",
    "status",
    "scope",
    "assumptions",
    "evidence",
    "last_verified",
    "verified_by",
}


def load_claim_ledger(path: Path | None = None) -> dict[str, Any]:
    """Load JSON and reject an unsupported schema or malformed top-level shape."""
    data = json.loads(Path(path or LEDGER_PATH).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError(f"Expected {SCHEMA}")
    if not isinstance(data.get("claims"), list):
        raise ValueError("Claim ledger must contain a claims array")
    return data


def validate_claim_ledger(path: Path | None = None) -> list[str]:
    """Validate required metadata, evidence paths, uniqueness, and supersession links."""
    data = load_claim_ledger(path)
    errors: list[str] = []
    claims = data["claims"]
    ids: set[str] = set()
    all_ids = {
        str(claim.get("id") or "")
        for claim in claims
        if isinstance(claim, dict) and claim.get("id")
    }
    for claim in claims:
        if not isinstance(claim, dict):
            errors.append("claim row must be an object")
            continue
        claim_id = str(claim.get("id") or "<missing-id>")
        missing = sorted(REQUIRED_FIELDS - claim.keys())
        if missing:
            errors.append(f"{claim_id}: missing fields {', '.join(missing)}")
        if claim_id in ids:
            errors.append(f"{claim_id}: duplicate id")
        ids.add(claim_id)
        if not isinstance(claim.get("assumptions"), list):
            errors.append(f"{claim_id}: assumptions must be an array")
        evidence = claim.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            errors.append(f"{claim_id}: evidence must be a non-empty array")
        else:
            for raw_path in evidence:
                evidence_path = (ROOT / str(raw_path)).resolve()
                if not evidence_path.is_relative_to(ROOT) or not evidence_path.is_file():
                    errors.append(f"{claim_id}: invalid or missing evidence path {raw_path}")
        external_references = claim.get("external_references", [])
        if not isinstance(external_references, list):
            errors.append(f"{claim_id}: external_references must be an array")
        else:
            for reference in external_references:
                if not isinstance(reference, dict):
                    errors.append(f"{claim_id}: external reference must be an object")
                    continue
                if not all(reference.get(field) for field in ("citation", "url", "role")):
                    errors.append(f"{claim_id}: external reference needs citation, url, and role")
                if not str(reference.get("url") or "").startswith("https://"):
                    errors.append(f"{claim_id}: external reference URL must use HTTPS")
        for relation in ("supersedes", "superseded_by"):
            target = claim.get(relation)
            if target and str(target) not in all_ids:
                errors.append(f"{claim_id}: {relation} target {target} is not in the ledger")
    return errors


def claim_by_id(claim_id: str, path: Path | None = None) -> dict[str, Any] | None:
    """Return one claim row by its stable identifier."""
    return next(
        (dict(row) for row in load_claim_ledger(path)["claims"] if row.get("id") == claim_id),
        None,
    )
