# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Regression tests for local webspace-source discovery."""

import hashlib
import json
import sys

import pytest

from ox_navigator.engine.merlin_webspace_source_search import main, search_export
from ox_navigator.engine.merlin_tools import route_tool


def entry(text, *, redacted=False):
    digest = hashlib.sha256(text.encode()).hexdigest()
    return {"content": text, "content_sha256": digest, "sha256": digest,
            "bytes": len(text.encode()), "redacted": redacted}


def test_search_reports_only_paths_lines_and_actual_coverage():
    export = {"files": {
        "a.md": entry("first\nAxiomZero here\nlast"),
        "b.md": entry("AXIOMZERO hidden", redacted=True),
        "c.png": {"content": None},
    }}
    report = search_export(export, "axiomzero")
    assert report["text_files_searched"] == 2
    assert report["files_without_text"] == 1
    assert report["redacted_text_files"] == 1
    assert report["results"][0]["lines"] == [2]
    assert report["results"][0]["original_bytes_match"]
    assert not report["results"][1]["original_bytes_match"]
    assert "AxiomZero here" not in str(report)
    assert not report["origin_authenticated"]


def test_search_reports_truncated_results_and_tampered_content():
    source = entry("needle")
    source["content"] = "needle modified"
    report = search_export({"files": {"a": source, "b": entry("needle")}}, "needle", limit=1)
    assert report["matched_files"] == 2 and report["results_truncated"]
    assert not report["results"][0]["exported_content_matches_digest"]
    assert not report["results"][0]["original_bytes_match"]


@pytest.mark.parametrize("query", ["ab", "   ", "bad\nquery", "x" * 121])
def test_invalid_queries_are_rejected(query):
    with pytest.raises(ValueError, match="query"):
        search_export({"files": {}}, query)


def test_many_matching_lines_are_bounded():
    report = search_export({"files": {"a": entry("needle\n" * 7)}}, "needle")
    assert report["results"][0]["lines"] == [1, 2, 3, 4, 5]
    assert report["results"][0]["line_matches_truncated"]


def test_unsafe_path_is_rejected():
    with pytest.raises(ValueError, match="relative paths"):
        search_export({"files": {"../hidden": entry("needle")}}, "needle")


def test_cli_fails_for_a_matching_entry_with_bad_digest(tmp_path, monkeypatch, capsys):
    damaged = entry("needle")
    damaged["sha256"] = "0" * 64
    source = tmp_path / "source.json"
    source.write_text(json.dumps({"files": {"a": damaged}}), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["merlin_webspace_source_search", str(source), "needle"])
    assert main() == 1
    report = json.loads(capsys.readouterr().out)
    assert not report["results"][0]["original_bytes_match"]


def test_navigator_search_is_opt_in_and_does_not_echo_query(tmp_path, monkeypatch):
    monkeypatch.delenv("PSICAT_WEBSPACE_SOURCE_EXPORT", raising=False)
    missing = route_tool("searchMerlinWebspaceSnapshot", {"query": "needle"})
    assert not missing["ok"]
    assert "not configured" in missing["error"]
    source = tmp_path / "source.json"
    source.write_text(json.dumps({"files": {"a.md": entry("needle in text")}}), encoding="utf-8")
    monkeypatch.setenv("PSICAT_WEBSPACE_SOURCE_EXPORT", str(source))
    result = route_tool("searchMerlinWebspaceSnapshot", {"query": "needle"})
    assert result["ok"]
    assert result["result"]["data"]["results"][0]["lines"] == [1]
    assert result["replay_artifact"]["args"]["query"] == "***REDACTED***"
    assert "needle" not in str(result)
    assert not route_tool("searchMerlinWebspaceSnapshot", {"query": "needle", "path": str(source)})["ok"]
    assert not route_tool("searchMerlinWebspaceSnapshot", {"query": "needle", "limit": 101})["ok"]
    tampered = entry("needle")
    tampered["content"] += " changed"
    source.write_text(json.dumps({"files": {"a.md": tampered}}), encoding="utf-8")
    mismatch = route_tool("searchMerlinWebspaceSnapshot", {"query": "needle"})
    assert not mismatch["ok"]
    assert "digest check" in mismatch["error"]
    tampered = entry("needle")
    tampered["sha256"] = "0" * 64
    source.write_text(json.dumps({"files": {"a.md": tampered}}), encoding="utf-8")
    assert not route_tool("searchMerlinWebspaceSnapshot", {"query": "needle"})["ok"]
