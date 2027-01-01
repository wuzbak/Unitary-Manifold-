# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Search a local webspace source export without executing its contents."""

from __future__ import annotations

import argparse
import hashlib
from itertools import islice
import json
from pathlib import Path
from typing import Any

from .merlin_webspace_skills import MAX_EXPORT_BYTES, _parse_json, _snapshot_metadata, _verified_content


def search_export(export: dict[str, Any], query: str, *, limit: int = 20) -> dict[str, Any]:
    """Return bounded file/line references, never the source text itself."""
    if not isinstance(export, dict) or not isinstance(export.get("files"), dict):
        raise ValueError("export must contain a files object")
    if not isinstance(query, str) or not query.strip() or not 3 <= len(query) <= 120 or query.splitlines() != [query]:
        raise ValueError("query must be a single line of 3 to 120 characters")
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer from 1 to 100")
    generated_at, commit = _snapshot_metadata(export)
    files = export["files"]
    if len(files) > 10000 or any(
        not isinstance(path, str) or not path or len(path) > 500
        or path.startswith("/") or "\\" in path
        or any(part in ("", ".", "..") for part in path.split("/"))
        or any(ord(char) < 32 or ord(char) == 127 for char in path)
        for path in files
    ):
        raise ValueError("export must contain at most 10000 valid relative paths")

    needle = query.casefold()
    text_files = redacted_files = missing_content = total_matches = 0
    results = []
    for path in sorted(files):
        entry = files[path]
        if not isinstance(entry, dict):
            raise ValueError("each file entry must be an object")
        if entry.get("content") is None:
            missing_content += 1
            continue
        if not isinstance(entry.get("content"), str) or not isinstance(entry.get("redacted"), bool):
            raise ValueError("text entries must contain text and a redaction flag")
        text_files += 1
        redacted_files += entry.get("redacted") is True
        content = entry["content"]
        if needle not in content.casefold():
            continue
        total_matches += 1
        if len(results) >= limit:
            continue
        content, original_matches = _verified_content(entry)
        digest_matches = hashlib.sha256(content.encode("utf-8")).hexdigest() == entry["content_sha256"]
        lines = list(islice(
            (number for number, line in enumerate(content.splitlines(), 1) if needle in line.casefold()), 6
        ))
        results.append({
            "path": path,
            "lines": lines[:5],
            "line_matches_truncated": len(lines) > 5,
            "exported_content_matches_digest": digest_matches,
            "original_bytes_match": original_matches,
            "redacted": entry["redacted"],
        })
    return {
        "generated_at": generated_at,
        "declared_commit": commit,
        "file_count": len(files),
        "text_files_searched": text_files,
        "files_without_text": missing_content,
        "redacted_text_files": redacted_files,
        "matched_files": total_matches,
        "results_truncated": total_matches > limit,
        "results": results,
        "origin_authenticated": False,
        "live_deployment_verified": False,
        "instructions_executed": False,
        "limitation": "Substring matches are not relevance, truth, or evidence of absence in omitted and redacted content.",
    }


def search_source_file(path: Path, query: str, *, limit: int = 20) -> dict[str, Any]:
    """Search one operator-selected file with an explicit input-size bound."""
    with path.open("rb") as handle:
        raw = handle.read(MAX_EXPORT_BYTES + 1)
    if len(raw) > MAX_EXPORT_BYTES:
        raise ValueError("export exceeds the 64 MiB limit")
    return search_export(_parse_json(raw), query, limit=limit)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local webspace machine-source JSON")
    parser.add_argument("query", help="Single-line substring to find")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    try:
        report = search_source_file(args.export, args.query, limit=args.limit)
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return 0 if all(
        item["exported_content_matches_digest"] and (item["redacted"] or item["original_bytes_match"])
        for item in report["results"]
    ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
