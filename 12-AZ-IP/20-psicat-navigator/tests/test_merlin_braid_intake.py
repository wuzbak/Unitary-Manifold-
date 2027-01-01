# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Boundary tests for imported webspace braid readings."""

import copy

import pytest

from ox_navigator.engine.merlin_braid_intake import inspect_braid_reading
from ox_navigator.engine.merlin_tools import _tool_manifest, route_tool


@pytest.fixture
def reading():
    return {
        "rules_version": "pentad-rules/2",
        "mode": "full",
        "recorded": True,
        "strands": [
            {"strand": role, "status": "ok", **(
                {"evidence": [{"kind": "repo", "ref": "docs/TRUTH_LAYER.md"}]} if role == "psi" else {}
            )}
            for role in ("psi", "phi", "jiminie", "eclipsa", "substrate")
        ],
        "verdict": {"status": "HARDGATE", "completeness": "complete"},
    }


def test_complete_input_is_not_authenticated_or_authorized(reading):
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "REVIEW_REQUIRED"
    assert not result["publication_authorized"]
    assert not result["origin_authenticated"]
    assert not result["source_verification_performed"]


def test_missing_safety_and_empty_grounding_are_not_a_high_status_pass(reading):
    reading["strands"][0]["evidence"][0]["ref"] = ""
    reading["strands"][3]["status"] = "unavailable"
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "INCOMPLETE"
    assert "eclipsa" in result["unavailable_roles"]
    assert "no_identifiable_grounding" in result["issues"]


def test_safety_refusal_blocks(reading):
    reading["strands"][3]["flags"] = ["unsafe"]
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "BLOCKED"
    assert "refusal" in result["issues"]


def test_safety_quarantine_is_not_treated_as_clear(reading):
    reading["strands"][3]["flags"] = ["input_quarantined"]
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "BLOCKED"
    assert "safety_quarantine" in result["issues"]


def test_unverified_met_objection_still_blocks(reading):
    reading["strands"][2]["objections"] = [{"falsifier": "independent observation", "met": True}]
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "BLOCKED"
    assert "falsifiable_objection_requires_review" in result["issues"]


def test_version_and_degraded_mode_are_explicit(reading):
    reading["rules_version"] = "newer"
    reading["mode"] = "degraded"
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "INCOMPLETE"
    assert {"unsupported_rules_version", "degraded_reading"} <= set(result["issues"])


def test_unrecorded_and_incomplete_verdict_are_explicit(reading):
    reading["recorded"] = False
    reading["verdict"]["completeness"] = "partial"
    result = inspect_braid_reading(reading)
    assert result["assessment"] == "INCOMPLETE"
    assert {"recording_not_asserted", "verdict_not_complete"} <= set(result["issues"])


def test_invalid_or_duplicate_roles_are_rejected(reading):
    reading["strands"][-1] = copy.deepcopy(reading["strands"][0])
    with pytest.raises(ValueError, match="unique recognized role"):
        inspect_braid_reading(reading)


def test_malformed_verdict_is_rejected(reading):
    reading["verdict"]["status"] = []
    with pytest.raises(ValueError, match="recognized status"):
        inspect_braid_reading(reading)


def test_malformed_objection_and_evidence_are_rejected(reading):
    reading["strands"][2]["objections"] = [{"falsifier": ["not text"], "met": True}]
    with pytest.raises(ValueError, match="string falsifier"):
        inspect_braid_reading(reading)
    reading["strands"][2]["objections"] = []
    reading["strands"][0]["evidence"][0]["ref"] = []
    with pytest.raises(ValueError, match="string kind and ref"):
        inspect_braid_reading(reading)


def test_navigator_tool_is_read_only_and_validates_input(reading):
    manifest = {item["name"]: item for item in _tool_manifest()["functions"]}
    assert "inspectMerlinBraidReading" in manifest
    reading["strands"][0]["evidence"][0]["note"] = "private content not for replay"
    result = route_tool("inspectMerlinBraidReading", {"reading": reading})
    assert result["ok"] is True
    assert result["result"]["data"]["publication_authorized"] is False
    assert result["replay_artifact"]["args"]["reading"] == "***REDACTED***"
    assert "private content not for replay" not in str(result)
    assert route_tool("inspectMerlinBraidReading", {})["ok"] is False
