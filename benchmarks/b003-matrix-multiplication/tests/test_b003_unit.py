from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def _mm():
    path = HERE / "matmul.py"
    spec = importlib.util.spec_from_file_location("b003_matmul", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b003_matmul"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_canonical_has_64_ones():
    mm = _mm()
    T = mm.canonical_matmul_tensor(4, 4, 4)
    ones = sum(T[i][j][k] for i in range(16) for j in range(16) for k in range(16))
    assert ones == 64


def test_half_int_scaling():
    mm = _mm()
    assert mm.complex_to_scaled(0.5, -0.5) == (1, -1)
