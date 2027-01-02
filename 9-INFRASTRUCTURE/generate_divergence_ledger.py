# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Generate a reproducible repository/webspace/Hugging Face divergence ledger."""

from __future__ import annotations

import argparse
import gzip
import json
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "9-INFRASTRUCTURE" / "divergence_ledger.json"
WEB_INDEX = (
    ROOT
    / "12-AZ-IP"
    / "20-psicat-navigator"
    / "ox_navigator"
    / "engine"
    / "data"
    / "raw"
    / "machine_index_2026-10-07.json.gz"
)


def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def repo_inventory() -> dict[str, Any]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    paths = [entry.decode("utf-8", "surrogateescape") for entry in proc.stdout.split(b"\0") if entry]
    suffixes = Counter(Path(path).suffix.lower() or "<none>" for path in paths)
    products = [
        child.name
        for child in (ROOT / "12-AZ-IP").iterdir()
        if child.is_dir() and child.name[:2].isdigit() and "-" in child.name
    ]
    return {
        "tracked_files": len(paths),
        "path_scope": "Git index only; untracked and unstaged paths are excluded.",
        "top_suffixes": dict(sorted(suffixes.items(), key=lambda item: (-item[1], item[0]))[:12]),
        "numbered_products": len(products),
    }


def hf_inventory() -> dict[str, Any]:
    root = ROOT / "hf-spaces"
    application_dirs: list[str] = []
    space_metadata_dirs: list[dict[str, str]] = []
    support_dirs: list[str] = []
    datasets: list[str] = []
    if root.exists():
        for child in sorted(root.iterdir()):
            if child.is_dir() and not child.name.startswith("."):
                if (child / "app.py").is_file() or (child / "Dockerfile").is_file():
                    application_dirs.append(child.name)
                readme = child / "README.md"
                text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
                frontmatter = ""
                if text.startswith("---\n") and "\n---" in text[4:]:
                    frontmatter = text[4 : text.index("\n---", 4)]
                sdk = re.search(r"^sdk:\s*([^\s#]+)", frontmatter, re.MULTILINE)
                if sdk:
                    space_metadata_dirs.append({"name": child.name, "sdk": sdk.group(1)})
                elif re.search(r"^size_categories:", frontmatter, re.MULTILINE):
                    datasets.append(child.name)
                elif child.name not in application_dirs:
                    support_dirs.append(child.name)
    local_readme = root / "README.md"
    declared_live_count = None
    if local_readme.is_file():
        match = re.search(
            r"^## Live Spaces \((\d+)\)",
            local_readme.read_text(encoding="utf-8"),
            re.MULTILINE,
        )
        if match:
            declared_live_count = int(match.group(1))
    return {
        "application_directories": len(application_dirs),
        "application_source_dirs": application_dirs,
        "space_metadata_directories": space_metadata_dirs,
        "dataset_directories": datasets,
        "shared_or_non_app_directories": support_dirs,
        "local_readme_declared_live_space_count": declared_live_count,
        "scope": "Local hf-spaces source tree only; not a live Hugging Face account inventory.",
    }


def webspace_inventory() -> dict[str, Any]:
    if not WEB_INDEX.exists():
        return {
            "snapshot_available": False,
            "snapshot": None,
            "live_surface": "NOT_CURRENTLY_VERIFIED",
        }
    with gzip.open(WEB_INDEX, "rt", encoding="utf-8") as handle:
        index = json.load(handle)
    coverage = index.get("coverage", {})
    frontend = coverage.get("frontend", {})
    backend = coverage.get("backend", {})
    provenance = index.get("provenance", {})
    return {
        "snapshot_available": True,
        "snapshot": str(WEB_INDEX.relative_to(ROOT)),
        "snapshot_generated_at": provenance.get("generated_at"),
        "routes": frontend.get("routes"),
        "component_files": frontend.get("component_files"),
        "lib_modules": frontend.get("lib_module_files"),
        "base44_agents": backend.get("agents"),
        "base44_functions": backend.get("functions"),
        "base44_entities": backend.get("entities"),
        "base44_workflows": backend.get("workflows"),
        "live_surface": "NOT_CURRENTLY_VERIFIED",
    }


def build_divergence_ledger() -> dict[str, Any]:
    return {
        "schema": "axiomzero.divergence-ledger/v1",
        "generated_at": _utcnow(),
        "authority": "This repository generator; external surfaces remain separately attributed",
        "surfaces": {
            "repository": repo_inventory(),
            "webspace_snapshot": webspace_inventory(),
            "huggingface_code": hf_inventory(),
        },
        "rules": [
            "A file count is an inventory measurement, not a quality or capability score.",
            "No live web or Hugging Face surface is marked verified by a stale snapshot.",
            "Different implementations may legitimately share contracts while retaining separate code.",
        ],
    }


def validate_divergence_ledger(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("schema") != "axiomzero.divergence-ledger/v1":
        errors.append("Unsupported divergence ledger schema")
    surfaces = data.get("surfaces")
    if not isinstance(surfaces, dict):
        return ["Missing surfaces mapping"]
    repo = surfaces.get("repository")
    hf = surfaces.get("huggingface_code")
    web = surfaces.get("webspace_snapshot")
    if not isinstance(repo, dict) or not isinstance(repo.get("tracked_files"), int):
        errors.append("Repository inventory missing tracked_files")
    if not isinstance(hf, dict) or not isinstance(hf.get("application_directories"), int):
        errors.append("Hugging Face inventory missing application_directories")
    if not isinstance(web, dict) or "live_surface" not in web:
        errors.append("Webspace inventory missing live_surface")
    return errors


def _comparable(data: dict[str, Any]) -> dict[str, Any]:
    """Strip generation timestamps so --check verifies inventory content, not clock churn."""
    comparable = json.loads(json.dumps(data))
    comparable.pop("generated_at", None)
    return comparable


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = build_divergence_ledger()
    errors = validate_divergence_ledger(data)
    if errors:
        print("\n".join(errors))
        return 2
    rendered = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if args.check:
        if not OUTPUT.exists():
            print(f"Missing generated ledger: {OUTPUT}")
            return 1
        checked = json.loads(OUTPUT.read_text(encoding="utf-8"))
        if _comparable(checked) != _comparable(data):
            print(f"Stale divergence ledger: {OUTPUT}")
            return 1
        print("Divergence ledger is current")
        return 0
    OUTPUT.write_text(rendered, encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
