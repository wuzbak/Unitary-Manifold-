# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Bounded read/computation DAG; effectful actions use the separate executor."""

from __future__ import annotations

from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from copy import deepcopy
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Callable, Any, Iterable, Mapping


# Deterministic reporting order, not a claim that failure types are equivalent.
_STATE_ORDER = {
    "OK": 0, "EMPTY": 1, "DEGRADED": 2, "BLOCKED": 3, "FAILED": 4, "TIMEOUT": 5,
}


def worst_state(states: Iterable[str]) -> str:
    """Return the least favorable reported state; an empty summary is invalid."""
    values = tuple(states)
    if not values:
        raise ValueError("at least one state is required")
    if any(state not in _STATE_ORDER for state in values):
        raise ValueError("unknown worker state")
    return max(values, key=_STATE_ORDER.__getitem__)


def carried_evidence(state: str) -> bool:
    """Whether a worker state carries an output, not whether that output is true."""
    if state not in _STATE_ORDER:
        raise ValueError("unknown worker state")
    return state in ("OK", "DEGRADED")


def is_standing(state: str) -> bool:
    """Only an ordinary, nonempty worker result is standing without qualification."""
    if state not in _STATE_ORDER:
        raise ValueError("unknown worker state")
    return state == "OK"


def _is_empty(value: Any) -> bool:
    return value is None or (
        isinstance(value, (str, bytes, list, tuple, dict, set, frozenset))
        and len(value) == 0
    )


@dataclass(frozen=True)
class Output:
    state: str
    value: Any = None
    blocked_by: tuple[str, ...] = ()
    error: str | None = None

    def as_dict(self) -> dict:
        return {"state": self.state, "value": self.value,
                "blocked_by": list(self.blocked_by), "error": self.error,
                "carries_output": carried_evidence(self.state)}


@dataclass(frozen=True)
class Node:
    name: str
    dependencies: tuple[str, ...]
    worker: Callable[[Mapping[str, Output]], Any] = field(repr=False)
    allow_empty: tuple[str, ...] = ()


def _worker_output(value: Any) -> Output:
    if not isinstance(value, Output):
        return Output("EMPTY" if _is_empty(value) else "OK", value)
    if value.state not in ("OK", "EMPTY", "DEGRADED"):
        raise ValueError("workers may return only OK, EMPTY or DEGRADED outputs")
    if value.blocked_by:
        raise ValueError("only the scheduler can mark blocked dependencies")
    if (value.state == "EMPTY") != _is_empty(value.value):
        raise ValueError("worker state does not match its output")
    if value.state in ("OK", "EMPTY") and value.error is not None:
        raise ValueError("OK and EMPTY outputs cannot carry an error")
    if value.state == "DEGRADED" and (
        not isinstance(value.error, str) or not value.error.strip()
    ):
        raise ValueError("degraded output must explain its fallback")
    return value


def run_dag(nodes: list[Node], *, max_workers: int = 3) -> dict[str, Output]:
    if type(max_workers) is not int or not 1 <= max_workers <= 5:
        raise ValueError("max_workers must be between 1 and 5")
    if not 1 <= len(nodes) <= 32 or len({node.name for node in nodes}) != len(nodes):
        raise ValueError("DAG requires 1..32 unique nodes")
    names = {node.name for node in nodes}
    if any(set(node.dependencies) - names for node in nodes):
        raise ValueError("unknown prerequisite")
    if any(set(node.allow_empty) - set(node.dependencies) for node in nodes):
        raise ValueError("allow_empty must name declared prerequisites")
    seen: set[str] = set()
    while True:
        ready = {node.name for node in nodes if set(node.dependencies) <= seen}
        expanded = seen | ready
        if expanded == seen:
            break
        seen = expanded
    if seen != names:
        raise ValueError("dependency cycle")
    remaining = {node.name: node for node in nodes}
    outputs: dict[str, Output] = {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        running = {}
        while remaining or running:
            for name, node in list(remaining.items()):
                if not set(node.dependencies) <= outputs.keys():
                    continue
                blocked = tuple(
                    dep for dep in node.dependencies
                    if not is_standing(outputs[dep].state)
                    and not (dep in node.allow_empty and outputs[dep].state == "EMPTY")
                )
                if blocked:
                    outputs[name] = Output("BLOCKED", blocked_by=blocked)
                elif len(running) < max_workers:
                    inputs = MappingProxyType({dep: deepcopy(outputs[dep]) for dep in node.dependencies})
                    running[pool.submit(node.worker, inputs)] = name
                else:
                    continue
                del remaining[name]
            if running:
                finished, _ = wait(running, return_when=FIRST_COMPLETED)
                for future in finished:
                    name = running.pop(future)
                    try:
                        outputs[name] = _worker_output(future.result())
                    except TimeoutError as exc:
                        outputs[name] = Output("TIMEOUT", error=f"{type(exc).__name__}: {exc}")
                    except Exception as exc:
                        outputs[name] = Output("FAILED", error=f"{type(exc).__name__}: {exc}")
    return {node.name: outputs[node.name] for node in nodes}
