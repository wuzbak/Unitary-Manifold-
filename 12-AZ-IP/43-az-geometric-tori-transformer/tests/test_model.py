# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026  AxiomZero Technologies & Consulting, SPC
"""Forward-pass and determinism tests for the assembled model."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from az_tori_transformer.model import GeometricToriTransformer, GeometricToriTransformerConfig
from az_tori_transformer.tensor import cross_entropy


def test_odd_num_heads_ratio_rejected() -> None:
    with pytest.raises(ValueError):
        GeometricToriTransformerConfig(vocab_size=10, dim=10, num_heads=4)


def test_odd_head_dim_rejected() -> None:
    with pytest.raises(ValueError):
        GeometricToriTransformerConfig(vocab_size=10, dim=12, num_heads=4)  # head_dim=3, odd


def test_forward_pass_shape() -> None:
    cfg = GeometricToriTransformerConfig(vocab_size=20, dim=16, num_heads=4, num_layers=2, seed=0)
    model = GeometricToriTransformer(cfg)
    tokens = np.random.default_rng(0).integers(0, 20, size=(3, 7))
    logits, attn_maps = model(tokens)
    assert logits.shape == (3, 7, 20)
    assert len(attn_maps) == 2
    assert attn_maps[0].shape == (3, 4, 7, 7)


def test_forward_pass_is_deterministic_given_seed() -> None:
    cfg = GeometricToriTransformerConfig(vocab_size=10, dim=8, num_heads=2, num_layers=1, seed=42)
    tokens = np.array([[1, 2, 3, 4]])
    logits_a, _ = GeometricToriTransformer(cfg)(tokens)
    logits_b, _ = GeometricToriTransformer(cfg)(tokens)
    assert np.allclose(logits_a.data, logits_b.data)


@pytest.mark.parametrize("positional_mode", ["toroidal", "rope", "rope_matched"])
@pytest.mark.parametrize("causal", [True, False])
def test_identical_token_values_cannot_encode_absolute_position(
    positional_mode: str, causal: bool,
) -> None:
    cfg = GeometricToriTransformerConfig(
        vocab_size=10, dim=8, num_heads=2, num_layers=2,
        positional_mode=positional_mode, causal=causal, seed=3,
    )
    model = GeometricToriTransformer(cfg)
    rng = np.random.default_rng(4)
    for block in model.blocks:
        if hasattr(block.attn, "relative_bias"):
            block.attn.relative_bias.data[:] = rng.normal(size=block.attn.relative_bias.shape)
    tokens = np.repeat(np.array([[1], [2]]), 12, axis=1)
    logits, _ = model(tokens)
    np.testing.assert_allclose(
        logits.data, np.repeat(logits.data[:, :1, :], tokens.shape[1], axis=1),
        atol=1e-12, rtol=1e-12,
    )
    assert not np.allclose(logits.data[0, 0], logits.data[1, 0])


def test_num_parameters_is_positive_and_matches_sum() -> None:
    cfg = GeometricToriTransformerConfig(vocab_size=10, dim=8, num_heads=2, num_layers=1, seed=0)
    model = GeometricToriTransformer(cfg)
    assert model.num_parameters() == sum(p.data.size for p in model.parameters())
    assert model.num_parameters() > 0


@pytest.mark.parametrize(("seed", "seq_len"), [(0, 3), (1, 4)])
def test_assembled_model_gradients_match_central_differences(seed: int, seq_len: int) -> None:
    cfg = GeometricToriTransformerConfig(
        vocab_size=5, dim=4, num_heads=1, num_layers=1, ff_hidden_dim=5, seed=seed, causal=False,
    )
    model = GeometricToriTransformer(cfg)
    rng = np.random.default_rng(seed + 10)
    tokens = rng.integers(0, cfg.vocab_size, size=(2, seq_len))
    targets = rng.integers(0, cfg.vocab_size, size=(2, seq_len))
    named = model.named_parameters()
    assert {id(p) for p in named.values()} == {id(p) for p in model.parameters()}
    assert len(named) == len(model.parameters())

    def loss_value() -> float:
        logits, _ = model(tokens)
        return float(cross_entropy(logits, targets).data)

    logits, _ = model(tokens)
    cross_entropy(logits, targets).backward()
    # A step sweep (1e-4 to 1e-7) showed O(h^2) embedding error at larger
    # steps in this composed model; 1e-7 kept both seed cases below 1e-7.
    step = 1e-7
    for name, parameter in named.items():
        numeric = np.empty_like(parameter.data)
        for index in np.ndindex(parameter.data.shape):
            original = parameter.data[index]
            parameter.data[index] = original + step
            plus = loss_value()
            parameter.data[index] = original - step
            minus = loss_value()
            parameter.data[index] = original
            numeric[index] = (plus - minus) / (2 * step)
        error = float(np.max(np.abs(parameter.grad - numeric)))
        assert error < 1e-7, f"{name}: max absolute gradient error {error:.3g}"
