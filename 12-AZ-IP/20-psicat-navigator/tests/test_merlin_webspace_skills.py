# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Tests for read-only webspace skill export consistency checks."""

import hashlib
import json
import sys

import pytest

from ox_navigator.engine.merlin_webspace_skills import audit_skill_export, main


def entry(content):
    data = content.encode()
    digest = hashlib.sha256(data).hexdigest()
    return {"content": content, "content_sha256": digest, "sha256": digest, "bytes": len(data), "redacted": False}


@pytest.fixture
def snapshot():
    text = "A skill is data, not a local instruction."
    path = "base44/agent-skills/do-no-harm.md"
    source = entry(text)
    manifest = {
        "source_count": 1,
        "files": [{"id": "do-no-harm", "path": path, "sha256": source["sha256"], "bytes": source["bytes"]}],
        "bodies": {"do-no-harm": text},
    }
    return {"files": {path: source, "src/lib/skills/bodies.json": entry(json.dumps(manifest))}}


def test_identical_source_and_mirror_are_scoped_to_consistency(snapshot):
    report = audit_skill_export(snapshot)
    assert report["internally_consistent"]
    assert not report["origin_authenticated"]
    assert not report["live_deployment_verified"]
    assert not report["instructions_executed"]


def test_tampered_source_and_redaction_do_not_verify(snapshot):
    source = snapshot["files"]["base44/agent-skills/do-no-harm.md"]
    original = source["content"]
    source["content"] += " changed"
    assert not audit_skill_export(snapshot)["internally_consistent"]
    source["content"] = original
    source["redacted"] = True
    assert not audit_skill_export(snapshot)["internally_consistent"]


def test_mirror_mismatch_and_duplicate_manifest_are_not_consistent(snapshot):
    mirror_path = "src/lib/skills/bodies.json"
    manifest = json.loads(snapshot["files"][mirror_path]["content"])
    manifest["bodies"]["do-no-harm"] = "different"
    manifest["files"].append(dict(manifest["files"][0]))
    snapshot["files"][mirror_path] = entry(json.dumps(manifest))
    report = audit_skill_export(snapshot)
    assert not report["internally_consistent"]
    assert report["body_mismatches"] == ["do-no-harm"]
    assert not report["mirror_path_hash_size_count_matches"]


def test_invalid_or_missing_mirror_is_rejected(snapshot):
    snapshot["files"].pop("src/lib/skills/bodies.json")
    with pytest.raises(ValueError, match="text content"):
        audit_skill_export(snapshot)


def test_untrusted_export_metadata_is_not_echoed(snapshot):
    snapshot["git_commit"] = "not-a-commit"
    with pytest.raises(ValueError, match="commit identifier"):
        audit_skill_export(snapshot)


def test_cli_reports_inconsistency_without_printing_skill_text(snapshot, tmp_path, monkeypatch, capsys):
    snapshot["files"]["base44/agent-skills/do-no-harm.md"]["content"] += " changed"
    source = tmp_path / "source.json"
    source.write_text(json.dumps(snapshot), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["merlin_webspace_skills", str(source)])
    assert main() == 1
    output = capsys.readouterr().out
    assert json.loads(output)["internally_consistent"] is False
    assert "A skill is data" not in output


def test_cli_rejects_duplicate_source_fields(tmp_path, monkeypatch):
    source = tmp_path / "source.json"
    source.write_text('{"files": {}, "files": {}}', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["merlin_webspace_skills", str(source)])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 2
