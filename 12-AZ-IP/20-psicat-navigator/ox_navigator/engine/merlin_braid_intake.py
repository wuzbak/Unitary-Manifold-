# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Read-only checks on an externally supplied webspace braid reading.

This is not the webspace reducer, a safety gate, or an authenticity check.
It never authorizes publication or treats an asserted reading as a real run.
"""

from __future__ import annotations

from typing import Any

ROLES = ("psi", "phi", "jiminie", "eclipsa", "substrate")
EVIDENCE_KINDS = frozenset({"arithmetic", "file", "web", "bank", "repo", "tool"})
CLAIM_STATUSES = frozenset({"NONE", "OPEN_GAP", "INTERPRETIVE", "DERIVED", "HARDGATE", "REFUSED", "UNAVAILABLE", "CONTESTED"})
RULES_VERSION = "pentad-rules/2"


def inspect_braid_reading(reading: dict[str, Any]) -> dict[str, Any]:
    """Flag incomplete or conflicting input without executing a strand or effect."""
    if not isinstance(reading, dict):
        raise ValueError("reading must be an object")
    raw_strands = reading.get("strands")
    if not isinstance(raw_strands, list) or len(raw_strands) > len(ROLES):
        raise ValueError("strands must be an array of at most five role readings")
    strands: dict[str, dict[str, Any]] = {}
    for row in raw_strands:
        if not isinstance(row, dict):
            raise ValueError("each strand must be an object")
        role = row.get("strand")
        if not isinstance(role, str) or role not in ROLES or role in strands:
            raise ValueError("each strand must have a unique recognized role")
        if row.get("status") not in ("ok", "unavailable", "refused"):
            raise ValueError("each strand must have a recognized availability status")
        strands[role] = row

    verdict = reading.get("verdict")
    if (
        not isinstance(verdict, dict)
        or not isinstance(verdict.get("status"), str)
        or verdict["status"] not in CLAIM_STATUSES
    ):
        raise ValueError("verdict must contain a recognized status")
    if reading.get("mode") not in ("full", "degraded"):
        raise ValueError("mode must be full or degraded")

    issues: list[str] = []
    blocked = False
    if reading.get("rules_version") != RULES_VERSION:
        issues.append("unsupported_rules_version")
    if reading.get("recorded") is not True:
        issues.append("recording_not_asserted")
    if verdict.get("completeness") != "complete":
        issues.append("verdict_not_complete")
    eclipsa = strands.get("eclipsa", {})
    flags = eclipsa.get("flags", [])
    if not isinstance(flags, list) or len(flags) > 100 or any(not isinstance(flag, str) for flag in flags):
        raise ValueError("ECLIPSA flags must be an array of strings")
    if eclipsa.get("status") == "refused" or "unsafe" in flags or verdict["status"] == "REFUSED":
        blocked = True
        issues.append("refusal")
    if "input_quarantined" in flags:
        blocked = True
        issues.append("safety_quarantine")
    unavailable = [role for role in ROLES if strands.get(role, {}).get("status") != "ok"]
    if unavailable:
        issues.append("roles_unavailable")
    if reading["mode"] == "degraded":
        issues.append("degraded_reading")

    evidence = strands.get("psi", {}).get("evidence", [])
    if not isinstance(evidence, list) or len(evidence) > 100:
        raise ValueError("PsiCat evidence must be an array of at most 100 items")
    if any(
        not isinstance(item, dict)
        or not isinstance(item.get("kind"), str)
        or not isinstance(item.get("ref"), str)
        for item in evidence
    ):
        raise ValueError("each evidence item must have string kind and ref")
    if not any(
        item["kind"] in EVIDENCE_KINDS and item["ref"].strip()
        for item in evidence
    ):
        issues.append("no_identifiable_grounding")

    objections = []
    for role in ("jiminie", "substrate"):
        items = strands.get(role, {}).get("objections", [])
        if not isinstance(items, list) or len(items) > 100 or any(not isinstance(item, dict) for item in items):
            raise ValueError("objections must be arrays of at most 100 objects")
        if any(
            not isinstance(item.get("falsifier", ""), str)
            or ("met" in item and not isinstance(item["met"], bool))
            for item in items
        ):
            raise ValueError("objections must have a string falsifier and boolean met flag")
        objections.extend(items)
    if any(item.get("falsifier", "").strip() for item in objections):
        issues.append("falsifiable_objection_requires_review")
        blocked = True
    if verdict["status"] in ("OPEN_GAP", "NONE", "UNAVAILABLE", "CONTESTED"):
        issues.append("verdict_requires_review")

    return {
        "assessment": "BLOCKED" if blocked else "INCOMPLETE" if issues else "REVIEW_REQUIRED",
        "issues": issues,
        "unavailable_roles": unavailable,
        "publication_authorized": False,
        "origin_authenticated": False,
        "source_verification_performed": False,
        "limitation": (
            "Read-only structural inspection of caller-supplied data; no strand, safety gate, "
            "source, receipt history or objection resolution was independently verified."
        ),
    }
