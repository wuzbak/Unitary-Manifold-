# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Inspect skill-source and UI-mirror consistency in a local webspace export.

The export is data, never an instruction source. Matching hashes establish
internal consistency only, not origin, deployment, or agent behavior.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import re
from pathlib import Path
from typing import Any

SKILL_PREFIX = "base44/agent-skills/"
MIRROR_PATH = "src/lib/skills/bodies.json"
MAX_EXPORT_BYTES = 64 * 1024 * 1024
_SKILL_PATH = re.compile(r"^base44/agent-skills/([a-z0-9][a-z0-9-]*)\.md$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key in JSON")
        result[key] = value
    return result


def _reject_constant(_value: str) -> None:
    raise ValueError("non-finite JSON value")


def _parse_json(raw: str | bytes) -> Any:
    return json.loads(raw, object_pairs_hook=_json_object, parse_constant=_reject_constant)


def _verified_content(entry: Any) -> tuple[str, bool]:
    if not isinstance(entry, dict) or not isinstance(entry.get("content"), str):
        raise ValueError("source entry must contain text content")
    if not isinstance(entry.get("redacted"), bool):
        raise ValueError("source entry must declare whether it was redacted")
    expected = entry.get("content_sha256")
    original = entry.get("sha256")
    if not isinstance(expected, str) or not _SHA256.fullmatch(expected):
        raise ValueError("source entry has an invalid content hash")
    if not isinstance(original, str) or not _SHA256.fullmatch(original):
        raise ValueError("source entry has an invalid original hash")
    try:
        data = entry["content"].encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("source content is not valid UTF-8") from exc
    content_matches = hashlib.sha256(data).hexdigest() == expected
    original_matches = (
        not entry["redacted"]
        and content_matches
        and hashlib.sha256(data).hexdigest() == original
        and isinstance(entry.get("bytes"), int)
        and not isinstance(entry["bytes"], bool)
        and len(data) == entry["bytes"]
    )
    return entry["content"], original_matches


def _snapshot_metadata(export: dict[str, Any]) -> tuple[str | None, str | None]:
    generated_at = export.get("generated_at")
    if generated_at is not None:
        if not isinstance(generated_at, str) or len(generated_at) > 40:
            raise ValueError("export generated_at must be an ISO timestamp")
        try:
            parsed_time = datetime.fromisoformat(generated_at.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("export generated_at must be an ISO timestamp") from exc
        if parsed_time.tzinfo is None or parsed_time.utcoffset() is None:
            raise ValueError("export generated_at must include a timezone")
    commit = export.get("git_commit")
    if commit is not None and (not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", commit)):
        raise ValueError("export git_commit must be a hexadecimal commit identifier")
    return generated_at, commit


def audit_skill_export(export: dict[str, Any]) -> dict[str, Any]:
    """Compare exported skill files against their declared generated UI mirror."""
    if not isinstance(export, dict) or not isinstance(export.get("files"), dict):
        raise ValueError("export must contain a files object")
    generated_at, commit = _snapshot_metadata(export)
    files = export["files"]
    paths = sorted(path for path in files if isinstance(path, str) and path.startswith(SKILL_PREFIX))
    if not paths or len(paths) > 100:
        raise ValueError("export must contain between 1 and 100 skill files")
    sources: dict[str, str] = {}
    source_integrity_failures = []
    for path in paths:
        match = _SKILL_PATH.fullmatch(path)
        if match is None:
            raise ValueError("skill path is not a supported Markdown filename")
        content, original_matches = _verified_content(files[path])
        sources[match.group(1)] = content
        if not original_matches:
            source_integrity_failures.append(match.group(1))

    mirror_text, mirror_integrity = _verified_content(files.get(MIRROR_PATH))
    try:
        mirror = _parse_json(mirror_text)
    except json.JSONDecodeError as exc:
        raise ValueError("skill mirror is not valid JSON") from exc
    if not isinstance(mirror, dict) or not isinstance(mirror.get("bodies"), dict) or not isinstance(mirror.get("files"), list):
        raise ValueError("skill mirror must contain bodies and files")
    bodies = mirror["bodies"]
    manifest = mirror["files"]
    if len(manifest) > 100 or any(not isinstance(item, dict) for item in manifest):
        raise ValueError("skill mirror files must be an array of at most 100 objects")
    if any(not isinstance(item.get("id"), str) for item in manifest):
        raise ValueError("each mirror file must have a string id")
    if any(not isinstance(key, str) or not isinstance(value, str) for key, value in bodies.items()):
        raise ValueError("skill mirror bodies must map ids to text")
    manifest_ids = [item["id"] for item in manifest]
    source_ids = set(sources)
    metadata_matches = (
        len(manifest_ids) == len(set(manifest_ids))
        and set(manifest_ids) == source_ids == set(bodies)
        and type(mirror.get("source_count")) is int
        and mirror["source_count"] == len(source_ids)
    )
    mismatched = sorted(key for key in source_ids if key not in bodies or bodies[key] != sources[key])
    manifest_by_id = {item["id"]: item for item in manifest}
    for ident, text in sources.items():
        item = manifest_by_id.get(ident, {})
        data = text.encode("utf-8")
        if (
            item.get("path") != f"{SKILL_PREFIX}{ident}.md"
            or item.get("sha256") != hashlib.sha256(data).hexdigest()
            or type(item.get("bytes")) is not int
            or item["bytes"] != len(data)
        ):
            metadata_matches = False

    return {
        "generated_at": generated_at,
        "declared_commit": commit,
        "source_count": len(source_ids),
        "mirror_body_count": len(bodies),
        "source_integrity_failures": source_integrity_failures,
        "mirror_export_integrity": mirror_integrity,
        "mirror_path_hash_size_count_matches": metadata_matches,
        "body_mismatches": mismatched,
        "internally_consistent": bool(
            not source_integrity_failures and mirror_integrity and metadata_matches and not mismatched
        ),
        "origin_authenticated": False,
        "live_deployment_verified": False,
        "instructions_executed": False,
        "limitation": "Checks internal export consistency only; it does not establish authenticity or live behavior.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local webspace machine-source JSON")
    args = parser.parse_args()
    with args.export.open("rb") as handle:
        raw = handle.read(MAX_EXPORT_BYTES + 1)
    if len(raw) > MAX_EXPORT_BYTES:
        parser.error("export exceeds the 64 MiB limit")
    try:
        report = audit_skill_export(_parse_json(raw))
    except (ValueError, UnicodeDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return 0 if report["internally_consistent"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
