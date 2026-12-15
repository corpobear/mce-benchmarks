"""Automated tests for B001."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def _fox():
    path = HERE / "fox_matrix.py"
    spec = importlib.util.spec_from_file_location("b001_fox_matrix", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b001_fox_matrix"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_omega_relation():
    fox = _fox()
    from sympy import simplify

    assert simplify(fox.ω**2 + fox.ω + 1) == 0


def test_reconstruction_matches_eq15():
    fox = _fox()
    cmp_ = fox.compare_matrices(fox.reconstruct_fox_matrix(), fox.published_matrix_eq15())
    assert cmp_["matches"] == 20
    assert not cmp_["mismatches"]


def test_minor_nonzero():
    fox = _fox()
    m = fox.nonzero_minor_eq16(fox.reconstruct_fox_matrix())
    assert m["nonzero"] and m["equal"]


def test_corruption_detected():
    fox = _fox()
    clean = fox.published_matrix_eq15()
    bad = fox.corrupt_entry(clean, 2, 3, 1)
    assert fox.consistency_check(clean)["consistent"]
    assert not fox.consistency_check(bad)["consistent"]
