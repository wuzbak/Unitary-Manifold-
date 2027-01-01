# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  ThomasCory Walker-Pearson
"""Explicit dataflow, independent parallelism and failure propagation."""

from threading import Barrier
import pytest

from az_weave.scheduler import Node, Output, carried_evidence, is_standing, run_dag, worst_state


def test_state_summary_never_improves_on_a_component():
    states = ("OK", "EMPTY", "DEGRADED", "BLOCKED", "FAILED", "TIMEOUT")
    for index, state in enumerate(states):
        assert worst_state([state, *states[:index]]) == state
    with pytest.raises(ValueError):
        worst_state([])
    with pytest.raises(ValueError):
        worst_state(["OK", "UNKNOWN"])
    assert [state for state in states if carried_evidence(state)] == ["OK", "DEGRADED"]
    assert [state for state in states if is_standing(state)] == ["OK"]


def test_empty_result_blocks_unless_the_dependency_is_explicitly_optional():
    outputs = run_dag([
        Node("source", (), lambda _: []),
        Node("required", ("source",), lambda _: pytest.fail("empty prerequisite")),
        Node("optional", ("source",), lambda rows: len(rows["source"].value),
             allow_empty=("source",)),
    ])
    assert outputs["source"].state == "EMPTY"
    assert outputs["required"].state == "BLOCKED"
    assert outputs["optional"].state == "OK"
    assert outputs["optional"].value == 0
    assert outputs["source"].as_dict()["carries_output"] is False


def test_degraded_output_is_reported_but_does_not_unblock_a_consumer():
    outputs = run_dag([
        Node("source", (), lambda _: Output("DEGRADED", {"fallback": True}, error="fallback used")),
        Node("consumer", ("source",), lambda _: pytest.fail("degraded prerequisite")),
    ])
    assert outputs["source"].state == "DEGRADED"
    assert outputs["source"].as_dict()["carries_output"] is True
    assert outputs["consumer"].state == "BLOCKED"


@pytest.mark.parametrize("value", [
    Output("OK", []),
    Output("EMPTY", {"value": 1}),
    Output("EMPTY", [], error="unavailable"),
    Output("OK", {"value": 1}, error="unavailable"),
    Output("DEGRADED", {"fallback": 1}),
    Output("DEGRADED", {"fallback": 1}, error="   "),
    Output("FAILED", error="worker cannot impersonate scheduler failure"),
])
def test_invalid_worker_state_fails_closed(value):
    output = run_dag([Node("source", (), lambda _: value)])["source"]
    assert output.state == "FAILED"
    assert output.error


def test_actual_producer_output_reaches_consumer():
    outputs = run_dag([
        Node("repo.read", (), lambda _: {"evidence": "actual file bytes"}),
        Node("provenance", ("repo.read",), lambda rows: rows["repo.read"].value["evidence"]),
    ])
    assert outputs["provenance"].value == "actual file bytes"


def test_independent_nodes_overlap():
    barrier = Barrier(2)
    def worker(_):
        barrier.wait(timeout=5)
        return True
    result = run_dag([Node("one", (), worker), Node("two", (), worker)], max_workers=2)
    assert all(value.state == "OK" for value in result.values())


def test_failed_prerequisite_blocks_descendants():
    def fail(_):
        raise ValueError("unavailable source")
    outputs = run_dag([Node("source", (), fail),
                       Node("reason", ("source",), lambda _: pytest.fail("missing prerequisite")),
                       Node("record", ("reason",), lambda _: pytest.fail("missing reasoning"))])
    assert outputs["source"].state == "FAILED"
    assert outputs["reason"].blocked_by == ("source",)
    assert outputs["record"].blocked_by == ("reason",)
    assert "unavailable source" in outputs["source"].error


def test_reported_timeout_is_distinct_and_blocks_descendants():
    def timeout(_):
        raise TimeoutError("source deadline exceeded")
    outputs = run_dag([
        Node("source", (), timeout),
        Node("reason", ("source",), lambda _: pytest.fail("timed-out prerequisite")),
    ])
    assert outputs["source"].state == "TIMEOUT"
    assert "deadline exceeded" in outputs["source"].error
    assert outputs["reason"].state == "BLOCKED"
    assert outputs["reason"].blocked_by == ("source",)


def test_consumers_cannot_mutate_another_consumers_evidence():
    def mutate(rows):
        rows["a"].value["text"] = "injected"
    outputs = run_dag([Node("a", (), lambda _: {"text": "source"}),
                       Node("b", ("a",), mutate),
                       Node("c", ("a",), lambda rows: rows["a"].value["text"])])
    assert outputs["c"].value == "source"
    assert outputs["a"].value == {"text": "source"}


@pytest.mark.parametrize("nodes", [
    [Node("a", ("a",), lambda _: None)],
    [Node("a", ("b",), lambda _: None)],
    [Node("a", (), lambda _: None), Node("a", (), lambda _: None)],
    [Node("a", (), lambda _: None, allow_empty=("missing",))],
])
def test_bad_graph_rejected_before_workers(nodes):
    with pytest.raises(ValueError):
        run_dag(nodes)
