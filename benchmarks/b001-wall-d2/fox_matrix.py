"""Independent Fox free-differential reconstruction of the Wall D(2) twisted boundary.

Primary source (OpenAI Math preprint, 2026-10-06), presentation and character
transcribed from build/sections/04-construction.tex / PDF Equation (15).
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp
from sympy import Integer, Matrix, simplify, sqrt

# Q(ω) with ω² + ω + 1 = 0 via ω = (-1 + sqrt(-3))/2 (primitive cube root).
ω = (-1 + sqrt(-3)) / 2
assert simplify(ω**2 + ω + 1) == 0

GENERATORS = ("x1", "a1", "x2", "a2", "s")


@dataclass(frozen=True)
class Character:
    """rho: generators -> Q(omega)^x."""

    values: tuple

    def __getitem__(self, gen_index: int):
        return self.values[gen_index]


def manuscript_character() -> Character:
    # rho(x1)=-1, rho(a1)=omega, rho(x2)=omega^2, rho(a2)=-1, rho(s)=1
    return Character(values=(-Integer(1), ω, ω**2, -Integer(1), Integer(1)))


def published_matrix_eq15() -> Matrix:
    """Equation (15) as published (rows = relators, columns = generators)."""
    z = ω
    return Matrix(
        [
            [1 - z, -2, 0, 0, 0],
            [0, 0, 2, z**2 - 1, 0],
            [1, 0, 0, -1, 0],
            [0, -(1 + z), 1, 0, 1 - z**2],
        ]
    )


def _fox_partial_word(syllables: list[tuple[int, int]], gen: int, rho: Character):
    """Evaluate partial Fox derivative of word w w.r.t. generator g at character rho.

    Fox rule: d(uv)/dg = du/dg + u*dv/dg,
    dg/dg = 1, d(g^{-1})/dg = -g^{-1}, and other generators contribute 0.
    For powers: d(g^n)/dg = 1+g+...+g^{n-1} (n>0),
                d(g^{-n})/dg = -(g^{-1}+...+g^{-n}) (n>0).
    """
    acc = Integer(0)
    prefix = Integer(1)
    for g_idx, exp in syllables:
        if g_idx == gen:
            if exp > 0:
                rg = rho[g_idx]
                s = Integer(0)
                pw = Integer(1)
                for _ in range(exp):
                    s += pw
                    pw *= rg
                acc += prefix * s
            elif exp < 0:
                n = -exp
                rg = rho[g_idx]
                s = Integer(0)
                inv = simplify(1 / rg)
                pw = inv
                for _ in range(n):
                    s += pw
                    pw *= inv
                acc += prefix * (-s)
        prefix *= rho[g_idx] ** exp
    return simplify(acc)


RELATORS: list[list[tuple[int, int]]] = [
    # indices: x1=0, a1=1, x2=2, a2=3, s=4
    [(0, 1), (1, 1), (0, -1), (1, -4)],  # r1
    [(2, 1), (3, 1), (2, -1), (3, -3)],  # r2
    [(0, 1), (3, -13)],  # r3
    [(4, 1), (2, 1), (4, -1), (1, -5)],  # r4
]


def reconstruct_fox_matrix(rho: Character | None = None) -> Matrix:
    """Independently reconstruct the 4x5 twisted Fox boundary matrix."""
    rho = rho or manuscript_character()
    rows = []
    for rel in RELATORS:
        rows.append([_fox_partial_word(rel, g, rho) for g in range(5)])
    return Matrix(rows)


def compare_matrices(A: Matrix, B: Matrix) -> dict:
    assert A.shape == B.shape
    matches = 0
    mismatches = []
    for i in range(A.rows):
        for j in range(A.cols):
            if simplify(A[i, j] - B[i, j]) == 0:
                matches += 1
            else:
                mismatches.append(
                    {
                        "row": i,
                        "col": j,
                        "left": str(simplify(A[i, j])),
                        "right": str(simplify(B[i, j])),
                    }
                )
    return {
        "entries": A.rows * A.cols,
        "matches": matches,
        "mismatches": mismatches,
    }


def nonzero_minor_eq16(D: Matrix) -> dict:
    """Minor on columns x1, a1, x2, s (indices 0,1,2,4); published value -4(1-omega^2)."""
    minor = D[:, [0, 1, 2, 4]]
    det = simplify(minor.det())
    expected = simplify(-4 * (1 - ω**2))
    return {
        "det": str(det),
        "expected": str(expected),
        "equal": simplify(det - expected) == 0,
        "nonzero": det != 0,
    }


def consistency_check(candidate: Matrix, rho: Character | None = None) -> dict:
    """Independent oracle: reconstructed Fox matrix must equal candidate entrywise."""
    recon = reconstruct_fox_matrix(rho)
    cmp_ = compare_matrices(recon, candidate)
    return {
        "consistent": cmp_["matches"] == cmp_["entries"] and not cmp_["mismatches"],
        "comparison": cmp_,
    }


def corrupt_entry(M: Matrix, row: int, col: int, delta=1) -> Matrix:
    """Return a copy of M with M[row,col] += delta (exact)."""
    out = M[:, :]
    out[row, col] = simplify(out[row, col] + delta)
    return out
