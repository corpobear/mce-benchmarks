"""Unit tests that do not require the full 593-vector download."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def _kissing():
    path = HERE / "kissing.py"
    spec = importlib.util.spec_from_file_location("b002_kissing", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b002_kissing"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_lemma_on_toy_valid():
    k = _kissing()
    # Two orthogonal vectors of equal norm: distance^2 = 2n >= n
    vectors = [[1, 0], [0, 1]]
    assert k.verify_pairwise(vectors)["valid"]


def test_lemma_detects_overlap():
    k = _kissing()
    vectors = [[2, 0], [1, 0]]  # distance^2=1 < max_norm=4
    assert not k.verify_pairwise(vectors)["valid"]
