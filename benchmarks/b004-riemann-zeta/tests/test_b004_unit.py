from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def _rz():
    path = HERE / "riemann.py"
    spec = importlib.util.spec_from_file_location("b004_riemann", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b004_riemann"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_equality_case_projections():
    import sympy as sp

    rz = _rz()
    # P = I_1 on R^1, Q = 0
    P = sp.Matrix([[1]])
    Q = sp.Matrix([[0]])
    assert rz.inequality_holds(P, Q, r=1, b=0)


def test_r_psi0_near_four_thirds():
    from mpmath import mp

    rz = _rz()
    c = rz.reconstruct_constants(prec=50)
    assert mp.mpf(c["R_psi0_error"]) < mp.mpf("1e-10")
