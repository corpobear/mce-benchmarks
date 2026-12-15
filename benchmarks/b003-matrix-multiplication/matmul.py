"""Exact verification of rank-48 <4,4,4> tensor decomposition via scaled Gaussian integers."""

from __future__ import annotations

import ast
import json
from collections import Counter
from pathlib import Path
from typing import Any


def _to_half_int(x: float) -> int:
    """Map a half-integer float to doubled integer (value * 2)."""
    y = round(x * 2)
    if abs(x * 2 - y) > 1e-9:
        raise ValueError(f"Not a half-integer: {x}")
    return int(y)


def complex_to_scaled(re: float, im: float) -> tuple[int, int]:
    return _to_half_int(re), _to_half_int(im)


def load_factors_json(path: Path) -> tuple[list[list[tuple[int, int]]], ...]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    factors = []
    for mat in raw["factors"]:
        scaled = []
        for row in mat:
            scaled.append([complex_to_scaled(c[0], c[1]) for c in row])
        factors.append(scaled)
    return tuple(factors)  # type: ignore


def extract_decomposition_from_notebook(nb_path: Path) -> dict:
    """Extract decomposition_444 factor arrays from the pinned notebook."""
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    for cell in nb.get("cells", []):
        src = "".join(cell.get("source", []))
        if "decomposition_444" in src and "np.array" in src:
            ns: dict[str, Any] = {}
            # Restricted exec of the data cell; notebook is pinned+hashed.
            import numpy as np

            exec(src, {"np": np}, ns)
            dec = ns["decomposition_444"]
            factors = []
            for arr in dec:
                mat = []
                for row in arr:
                    mat.append([[float(v.real), float(v.imag)] for v in row])
                factors.append(mat)
            return {"factors": factors}
    raise ValueError("decomposition_444 not found")


def canonical_matmul_tensor(n: int = 4, m: int = 4, p: int = 4) -> list[list[list[int]]]:
    """Canonical <n,m,p> tensor with 0/1 entries (unscaled)."""
    T = [[[0 for _ in range(p * n)] for _ in range(m * p)] for _ in range(n * m)]
    for i in range(n):
        for j in range(m):
            for k in range(p):
                T[i * m + j][j * p + k][k * n + i] = 1
    return T


def mul_gauss(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    """Multiply scaled Gaussian integers (already ×2 each); result is ×4."""
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def reconstruct_tensor_scaled(factors: tuple) -> list[list[list[tuple[int, int]]]]:
    """Reconstruct tensor with entries as scaled Gaussian (factor scale^3 = 8).

    Each factor entry is value*2. Outer product of three factors has scale 8.
    Canonical 0/1 tensor corresponds to (8,0) for ones when comparing after *8.
    """
    A, B, C = factors
    n_rows, rank = len(A), len(A[0])
    m_rows = len(B)
    p_rows = len(C)
    # initialize zeros as (0,0)
    T = [[[(0, 0) for _ in range(p_rows)] for _ in range(m_rows)] for _ in range(n_rows)]
    for r in range(rank):
        for i in range(n_rows):
            ai = A[i][r]
            for j in range(m_rows):
                bij = mul_gauss(ai, B[j][r])
                for k in range(p_rows):
                    # bij is scale 4; * C (scale 2) => scale 8
                    prod = (bij[0] * C[k][r][0] - bij[1] * C[k][r][1], bij[0] * C[k][r][1] + bij[1] * C[k][r][0])
                    cur = T[i][j][k]
                    T[i][j][k] = (cur[0] + prod[0], cur[1] + prod[1])
    return T


def compare_to_canonical(T_scaled, n=4, m=4, p=4) -> dict[str, Any]:
    """Compare reconstructed scaled tensor to canonical * 8."""
    canon = canonical_matmul_tensor(n, m, p)
    matches = 0
    mismatches = []
    total = n * m * m * p * p * n
    for i in range(n * m):
        for j in range(m * p):
            for k in range(p * n):
                expected = (8 * canon[i][j][k], 0)
                got = T_scaled[i][j][k]
                if got == expected:
                    matches += 1
                else:
                    if len(mismatches) < 20:
                        mismatches.append({"ijk": [i, j, k], "got": list(got), "expected": list(expected)})
    return {"total": total, "matches": matches, "mismatches": mismatches, "correct": matches == total}


def factor_shapes(factors) -> list[list[int]]:
    return [[len(f), len(f[0])] for f in factors]


def count_coeffs(factors) -> int:
    return sum(len(f) * len(f[0]) for f in factors)


def corrupt_all_coeffs_plus_half(factors):
    """Add +0.5 to every real part => +1 on scaled real component."""
    out = []
    for mat in factors:
        om = []
        for row in mat:
            om.append([(re + 1, im) for re, im in row])
        out.append(om)
    return tuple(out)


def remove_rank_one_term(factors, r: int):
    out = []
    for mat in factors:
        om = []
        for row in mat:
            new_row = list(row)
            new_row[r] = (0, 0)
            om.append(new_row)
        out.append(om)
    return tuple(out)


def incorrect_entry_count(T_scaled, n=4, m=4, p=4) -> int:
    canon = canonical_matmul_tensor(n, m, p)
    bad = 0
    for i in range(n * m):
        for j in range(m * p):
            for k in range(p * n):
                expected = (8 * canon[i][j][k], 0)
                if T_scaled[i][j][k] != expected:
                    bad += 1
    return bad
