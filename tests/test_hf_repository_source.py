# SPDX-License-Identifier: LicenseRef-Defensive-Public-Commons-1.0
# Copyright (C) 2026  ThomasCory Walker-Pearson

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hf-spaces"))

from space_core import repository_source as source


class _Response:
    def __init__(self, payload: bytes):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self, size: int) -> bytes:
        return self.payload[:size]


def _json_response(payload: object) -> _Response:
    return _Response(json.dumps(payload).encode("utf-8"))


def test_load_uses_one_commit_for_status_and_registry():
    revision = "a" * 40
    status = json.loads(
        (ROOT / "9-INFRASTRUCTURE" / "um_live_status.json").read_text(encoding="utf-8")
    )
    registry = json.loads(
        (ROOT / "12-AZ-IP" / "IP_REGISTRY.json").read_text(encoding="utf-8")
    )
    responses = {
        f"{source.API_ROOT}/commits/main": _json_response({"sha": revision}),
        f"{source.RAW_ROOT}/{revision}/9-INFRASTRUCTURE/um_live_status.json": _json_response(status),
        f"{source.RAW_ROOT}/{revision}/12-AZ-IP/IP_REGISTRY.json": _json_response(registry),
    }
    requested: list[str] = []

    def opener(request, *, timeout):
        requested.append(request.full_url)
        assert timeout == source.TIMEOUT_SECONDS
        return responses[request.full_url]

    result = source.load_repository_source(opener=opener)

    assert result["schema_version"] == source.SOURCE_SCHEMA
    assert result["revision"] == revision
    assert result["registry_schema"] == registry["schema"]
    assert len(result["products"]) == len(registry["products"])
    assert len(requested) == 3
    assert all(revision in url for url in requested[1:])
    assert result["products"][0]["path"].startswith("12-AZ-IP/")


@pytest.mark.parametrize(
    "payload",
    [
        b'{"sha":"valid","sha":"ambiguous"}',
        b'{"count":NaN}',
    ],
)
def test_json_reader_rejects_ambiguous_and_nonfinite_payloads(payload):
    with pytest.raises(source.RepositorySourceError, match="invalid JSON"):
        source._read_json(
            "https://example.invalid/data.json",
            opener=lambda *_args, **_kwargs: _Response(payload),
            timeout=1,
            source_name="Fixture",
        )


@pytest.mark.parametrize("path", ["../escape", "12-AZ-IP/../escape", "https://example.invalid"])
def test_registry_paths_cannot_escape_repository_tree(path):
    with pytest.raises(source.RepositorySourceError):
        source._validate_products(
            {"schema": "fixture/v1", "products": [{"name": "bad", "link": path}]}
        )


def test_renderers_escape_registry_text_and_keep_unknown_distinct_from_zero():
    data = {
        "schema_version": source.SOURCE_SCHEMA,
        "revision": "b" * 40,
        "revision_url": "https://github.com/wuzbak/Unitary-Manifold-/tree/" + "b" * 40,
        "registry_schema": "<script>alert(1)</script>",
        "products": [
            {
                "name": "<img src=x onerror=alert(1)>",
                "path": "12-AZ-IP/01-example",
                "version": "1.0",
                "trl": "Not assessed",
                "description": "<script>alert(2)</script>",
            }
        ],
        "status": {
            "meta": {"version": "<b>test</b>", "sprint": None},
            "tests": {"passed": 0, "skipped": None, "deselected": None, "failed": False},
            "lean4": {"theorem_count": None},
            "pillars": {"total_slots": 0, "hardgate_count": None, "next_slot": None},
        },
    }

    status_html = source.render_status_html(data)
    products_html = source.render_product_catalog_html(data)

    assert "<script>" not in status_html + products_html
    assert "&lt;script&gt;" in products_html
    assert "&lt;img" in products_html
    assert "0 passed" in status_html
    assert "Unavailable failed" in status_html
    assert "does not establish Hugging Face runtime health" in status_html
    assert "not a live Hugging Face deployment list" in products_html


def test_unavailable_source_is_reported_without_stale_fallback():
    html = source.render_unavailable_html(source.RepositorySourceError("<script>offline</script>"))
    assert "&lt;script&gt;" in html
    assert "No cached value is being presented as current." in html
