# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Descriptive synthetic training and parameter-matched rotary comparisons.

Checks two separate properties without claiming real-corpus superiority:

1. The toroidal mechanism is not merely a theoretical model structure — it
   actually trains and converges on a concrete task (shared with the
   standard-RoPE control arm defined in ``baseline_attention.py``), using
   the project's own from-scratch autograd engine end to end.
2. The newer matched-bias ablation has matching trainable parameter counts
   and reports observed results. A 12-position task does not match the
   first rotary pair's 74-position orbit. The historical unmatched RoPE
   comparison cannot establish periodicity as the cause of a loss difference.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from az_tori_transformer.train_demo import run_toroidal_copy_demo
from az_tori_transformer import positional_ablation
from az_tori_transformer.positional_ablation import run_positional_ablation
from az_tori_transformer.model import GeometricToriTransformer, GeometricToriTransformerConfig


def test_both_positional_modes_train_and_converge() -> None:
    """Both arms must actually learn the task, not just execute without error."""
    for mode in ("toroidal", "rope", "rope_matched"):
        report = run_toroidal_copy_demo(seq_len=12, vocab_size=8, shift=4, steps=150, seed=0, positional_mode=mode)
        assert report["final_loss"] < report["initial_loss"] * 0.5, mode
        assert report["eval_accuracy"] > 0.5, mode


def test_matched_parameter_ablation_is_auditable_and_descriptive() -> None:
    report = run_positional_ablation(seq_len=8, shift=5, steps=12, seed=3, dim=8, num_heads=2)
    toroidal = report["arms"]["toroidal"]
    rope = report["arms"]["rope_matched"]
    assert report["evidence_scope"] == "descriptive synthetic ablation; not a real-corpus benchmark"
    assert report["matched_parameter_count"] == toroidal["parameter_count"] == rope["parameter_count"]
    assert toroidal["trainable_parameter_count"] == rope["trainable_parameter_count"]
    assert toroidal["active_parameter_count"] is rope["active_parameter_count"] is None
    assert report["active_parameter_count_status"] == "NOT_MEASURED"
    assert report["shared_settings"]["training_bias_buckets_accessed_per_head"] == 8
    assert report["comparison"].endswith("same learned circular-bank bias")
    assert all(np.isfinite(arm[key]) for arm in (toroidal, rope) for key in ("initial_loss", "final_loss", "eval_accuracy"))


def test_longer_evaluation_preserves_training_length_result_and_is_reproducible() -> None:
    settings = dict(seq_len=4, shift=2, steps=2, seed=3, dim=8, num_heads=2)
    regular = run_positional_ablation(**settings)
    extended = run_positional_ablation(**settings, eval_seq_len=8)
    repeated = run_positional_ablation(**settings, eval_seq_len=8)
    assert extended == repeated
    assert extended["shared_settings"]["eval_seq_len"] == 8
    for mode in ("toroidal", "rope_matched"):
        assert extended["arms"][mode]["eval_accuracy"] == regular["arms"][mode]["eval_accuracy"]
        longer = extended["arms"][mode]["longer_evaluation"]
        assert longer["seq_len"] == 8
        assert 0.0 <= longer["eval_accuracy"] <= 1.0


@pytest.mark.parametrize("eval_seq_len", [0, 4])
def test_longer_evaluation_requires_a_longer_sequence(eval_seq_len: int) -> None:
    with pytest.raises(ValueError, match="greater than the training seq_len"):
        run_positional_ablation(seq_len=4, eval_seq_len=eval_seq_len, steps=1)


def test_longer_evaluation_uses_identical_batches_for_both_arms(monkeypatch) -> None:
    batches = []
    original = positional_ablation.toroidal_copy_batch

    def record_batch(*args, **kwargs):
        tokens, targets = original(*args, **kwargs)
        batches.append((tokens.copy(), targets.copy()))
        return tokens, targets

    monkeypatch.setattr(positional_ablation, "toroidal_copy_batch", record_batch)
    run_positional_ablation(seq_len=4, eval_seq_len=8, shift=2, steps=1, dim=8, num_heads=2)
    assert len(batches) == 6
    for left, right in zip(batches[:3], batches[3:]):
        assert np.array_equal(left[0], right[0])
        assert np.array_equal(left[1], right[1])


def test_cli_runs_longer_evaluation() -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve().parents[1] / "run.py"),
         "ablate", "--seq-len", "4", "--eval-seq-len", "8", "--steps", "1"],
        check=True, capture_output=True, text=True,
    )
    report, _ = json.JSONDecoder().raw_decode(result.stdout)
    assert report["shared_settings"]["seq_len"] == 4
    assert report["arms"]["toroidal"]["longer_evaluation"]["seq_len"] == 8
    assert report["arms"]["rope_matched"]["longer_evaluation"]["seq_len"] == 8


def test_legacy_rope_comparison_has_304_fewer_parameters() -> None:
    counts = {
        mode: GeometricToriTransformer(GeometricToriTransformerConfig(
            vocab_size=8, dim=16, num_heads=4, num_layers=2,
            causal=False, seed=0, positional_mode=mode,
        )).num_parameters()
        for mode in ("toroidal", "rope", "rope_matched")
    }
    assert counts["toroidal"] == counts["rope_matched"] == 7064
    assert counts["rope"] == 6760
