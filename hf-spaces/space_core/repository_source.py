# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Read repository-owned status and product data at one pinned revision."""

from __future__ import annotations

import json
import re
from html import escape
from pathlib import PurePosixPath
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

REPOSITORY = "wuzbak/Unitary-Manifold-"
API_ROOT = f"https://api.github.com/repos/{REPOSITORY}"
RAW_ROOT = f"https://raw.githubusercontent.com/{REPOSITORY}"
SOURCE_SCHEMA = "axiomzero.repository-source/v1"
TIMEOUT_SECONDS = 5
MAX_JSON_BYTES = 2_000_000
_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


class RepositorySourceError(RuntimeError):
    """A repository source could not be read or failed validation."""


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value: str) -> None:
    raise ValueError(f"non-finite JSON constant: {value}")


def _read_json(
    url: str,
    *,
    opener: Callable[..., Any],
    timeout: int,
    source_name: str,
) -> Any:
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "AxiomZero-HF-Repository-Source",
        },
    )
    try:
        with opener(request, timeout=timeout) as response:
            raw = response.read(MAX_JSON_BYTES + 1)
    except (HTTPError, URLError, OSError, TimeoutError) as exc:
        raise RepositorySourceError(
            f"{source_name} unavailable ({type(exc).__name__})."
        ) from exc
    if len(raw) > MAX_JSON_BYTES:
        raise RepositorySourceError(f"{source_name} exceeded the JSON size limit.")
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise RepositorySourceError(f"{source_name} returned invalid JSON.") from exc


def _safe_repository_path(value: Any) -> str:
    if not isinstance(value, str) or not value or "\\" in value or "://" in value:
        raise RepositorySourceError("Product registry contains an invalid repository path.")
    candidate = value.strip("/")
    parts = candidate.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise RepositorySourceError("Product registry contains an unsafe repository path.")
    path = PurePosixPath(candidate)
    if path.is_absolute() or any(char in candidate for char in "?#"):
        raise RepositorySourceError("Product registry contains an unsafe repository path.")
    if parts[0] != "12-AZ-IP":
        candidate = f"12-AZ-IP/{candidate}"
    return candidate


def _validate_status(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict) or any(
        not isinstance(payload.get(key), dict)
        for key in ("meta", "tests", "lean4", "pillars")
    ):
        raise RepositorySourceError("Repository live-status artifact failed validation.")
    return payload


def _validate_products(payload: Any) -> list[dict[str, Any]]:
    if (
        not isinstance(payload, dict)
        or not isinstance(payload.get("schema"), str)
        or not isinstance(payload.get("products"), list)
    ):
        raise RepositorySourceError("Repository product registry failed validation.")

    products: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for item in payload["products"]:
        if not isinstance(item, dict) or not isinstance(item.get("name"), str):
            raise RepositorySourceError("Product registry contains an invalid product.")
        path = _safe_repository_path(item.get("link"))
        if path in seen_paths:
            raise RepositorySourceError("Product registry contains duplicate paths.")
        seen_paths.add(path)
        products.append(
            {
                "name": item["name"],
                "path": path,
                "version": item.get("version"),
                "trl": item.get("trl"),
                "description": item.get("description"),
            }
        )
    return products


def load_repository_source(
    *,
    opener: Callable[..., Any] = urlopen,
    timeout: int = TIMEOUT_SECONDS,
) -> dict[str, Any]:
    """Load status and product registry pinned to the same Git commit."""
    revision_payload = _read_json(
        f"{API_ROOT}/commits/main",
        opener=opener,
        timeout=timeout,
        source_name="Repository revision",
    )
    revision = revision_payload.get("sha") if isinstance(revision_payload, dict) else None
    if not isinstance(revision, str) or not _SHA_RE.fullmatch(revision):
        raise RepositorySourceError("GitHub returned an invalid repository revision.")

    def read_at(path: str, label: str) -> Any:
        return _read_json(
            f"{RAW_ROOT}/{revision}/{path}",
            opener=opener,
            timeout=timeout,
            source_name=label,
        )

    status = _validate_status(read_at("9-INFRASTRUCTURE/um_live_status.json", "Live status"))
    registry = read_at("12-AZ-IP/IP_REGISTRY.json", "Product registry")
    products = _validate_products(registry)
    return {
        "schema_version": SOURCE_SCHEMA,
        "repository": REPOSITORY,
        "revision": revision,
        "revision_url": f"https://github.com/{REPOSITORY}/tree/{revision}",
        "status": status,
        "registry_schema": registry["schema"],
        "products": products,
    }


def _display(value: Any) -> str:
    if value is None or isinstance(value, bool):
        return "Unavailable"
    if isinstance(value, int) and value >= 0:
        return f"{value:,}"
    if isinstance(value, str) and value:
        return escape(value)
    return "Unavailable"


def render_status_html(source: dict[str, Any]) -> str:
    status = source["status"]
    meta = status["meta"]
    tests = status["tests"]
    lean4 = status["lean4"]
    pillars = status["pillars"]
    rows = (
        ("Source contract", source["schema_version"]),
        ("Repository revision", source["revision"][:12]),
        ("Version / sprint", f"{_display(meta.get('version'))} / {_display(meta.get('sprint'))}"),
        ("Recorded tests", f"{_display(tests.get('passed'))} passed · {_display(tests.get('skipped'))} skipped · {_display(tests.get('deselected'))} deselected · {_display(tests.get('failed'))} failed"),
        ("Lean theorem inventory", _display(lean4.get("theorem_count"))),
        ("Pillar slots", f"{_display(pillars.get('total_slots'))} total; {_display(pillars.get('hardgate_count'))} registered hardgate; next {_display(pillars.get('next_slot'))}"),
    )
    table = "".join(
        f"<tr><th>{escape(label)}</th><td>{value}</td></tr>"
        for label, value in rows
    )
    revision_url = escape(source["revision_url"], quote=True)
    return (
        "<section><h3>Monorepo source snapshot</h3>"
        f"<table>{table}</table>"
        f'<p>Source: <a href="{revision_url}">{escape(source["revision"][:12])}</a>. '
        "This verifies the repository reads only; it does not establish Hugging Face "
        "runtime health, Base44 parity, or scientific confirmation.</p></section>"
    )


def render_product_catalog_html(source: dict[str, Any]) -> str:
    revision = source["revision"]
    rows: list[str] = []
    for product in source["products"]:
        path = product["path"]
        url = f"https://github.com/{REPOSITORY}/tree/{revision}/{quote(path, safe='/-_.')}"
        rows.append(
            "<tr>"
            f'<td><a href="{escape(url, quote=True)}">{escape(product["name"])}</a></td>'
            f"<td>{_display(product.get('version'))}</td>"
            f"<td>{_display(product.get('trl'))}</td>"
            f"<td>{_display(product.get('description'))}</td>"
            "</tr>"
        )
    revision_url = escape(source["revision_url"], quote=True)
    return (
        "<section><h3>Repository product registry</h3>"
        f"<p>{len(source['products'])} entries via "
        f"<code>{escape(source['schema_version'])}</code> from registry "
        f"<code>{escape(source['registry_schema'])}</code> at "
        f'<a href="{revision_url}">{escape(revision[:12])}</a>. '
        "This is a repository inventory, not a live Hugging Face deployment list.</p>"
        "<table><thead><tr><th>Product</th><th>Version</th><th>TRL</th>"
        f"<th>Description</th></tr></thead><tbody>{''.join(rows)}</tbody></table></section>"
    )


def render_unavailable_html(error: RepositorySourceError) -> str:
    return (
        "<p>Repository source unavailable: "
        f"{escape(str(error))} No cached value is being presented as current.</p>"
    )
