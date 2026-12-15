"""Finite-domain Lemma 3.2 checks and Lemma 5.6 constant reconstruction."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterator

import sympy as sp
from mpmath import mp


def hs_norm_sq(M: sp.Matrix) -> sp.Expr:
    """Frobenius/HS norm squared: Tr(M^* M) for Hermitian equals sum |entries|^2 with off-diag counted twice in real form.
    For complex Hermitian with rational real/imag parts stored as Matrix over QQ(I) or as real-symmetric blocks.
    We represent Hermitian matrices as sympy Hermitian Matrix over QQ.
    """
    return sp.simplify(sp.trace(M.H * M))


def n_plus(M: sp.Matrix) -> int:
    """Number of strictly positive eigenvalues (exact via characteristic polynomial / eigenvals)."""
    ev = M.eigenvals()
    count = 0
    for val, mult in ev.items():
        if sp.simplify(val).is_real is False:
            # Should be real for Hermitian; coerce
            val = sp.re(sp.simplify(val))
        if val > 0:
            count += int(mult)
    return count


def is_psd(M: sp.Matrix) -> bool:
    ev = M.eigenvals()
    for val in ev:
        v = sp.simplify(val)
        if v.is_real is False:
            v = sp.re(v)
        if v < 0:
            return False
    return True


def matrix_rank(M: sp.Matrix) -> int:
    return int(M.rank())


def inequality_holds(P: sp.Matrix, Q: sp.Matrix, r: int, b: int) -> bool:
    """Eq. (3.1): r >= 2 tr P + 4 tr Q - 4b - ||P+Q||_HS^2."""
    lhs = sp.Integer(r)
    rhs = 2 * sp.trace(P) + 4 * sp.trace(Q) - 4 * b - hs_norm_sq(P + Q)
    return sp.simplify(lhs - rhs) >= 0


def equality_case(P: sp.Matrix, Q: sp.Matrix, r: int, b: int) -> bool:
    lhs = sp.Integer(r)
    rhs = 2 * sp.trace(P) + 4 * sp.trace(Q) - 4 * b - hs_norm_sq(P + Q)
    return sp.simplify(lhs - rhs) == 0


@dataclass(frozen=True)
class DomainSpec:
    """Documented finite domain for Hermitian pairs (P, Q)."""

    name: str
    dimensions: tuple[int, ...]
    # Diagonal entries for generating diagonal Hermitian matrices over a coeff set
    diag_values: tuple[int, ...]
    # Off-diagonal real values (imag set to 0 for a real-symmetric subdomain)
    offdiag_values: tuple[int, ...]
    description: str


DEFAULT_DOMAIN = DomainSpec(
    name="H_real_symmetric_small_v1",
    dimensions=(1, 2),
    diag_values=(-2, -1, 0, 1, 2),
    offdiag_values=(-1, 0, 1),
    description=(
        "NEW documented domain (prior 569025-pair experiment not reconstructible): "
        "real symmetric matrices of size d∈{1,2} with diagonal entries in "
        "{-2,-1,0,1,2} and off-diagonal entries in {-1,0,1}. "
        "Pairs (P,Q) retained only when P is positive semidefinite. "
        "For each admissible pair, test Eq. (3.1) with r=rank(P) and b=n_+(Q). "
        "Results are not tuned to match prior counts."
    ),
)


def iter_real_symmetric(d: int, diag_vals: tuple[int, ...], off_vals: tuple[int, ...]) -> Iterator[sp.Matrix]:
    # Number of independent entries: d diag + d(d-1)/2 off
    import itertools

    n_off = d * (d - 1) // 2
    for diag in itertools.product(diag_vals, repeat=d):
        for off in itertools.product(off_vals, repeat=n_off):
            M = sp.zeros(d)
            for i, v in enumerate(diag):
                M[i, i] = v
            k = 0
            for i in range(d):
                for j in range(i + 1, d):
                    M[i, j] = off[k]
                    M[j, i] = off[k]
                    k += 1
            yield M


def _prep_matrices(d: int, spec: DomainSpec):
    """Precompute matrices with cached invariants."""
    out = []
    for M in iter_real_symmetric(d, spec.diag_values, spec.offdiag_values):
        out.append(
            {
                "M": M,
                "psd": is_psd(M),
                "rank": matrix_rank(M),
                "n_plus": n_plus(M),
                "trace": sp.trace(M),
                "as_list": [[int(M[i, j]) for j in range(d)] for i in range(d)],
            }
        )
    return out


def evaluate_domain(spec: DomainSpec = DEFAULT_DOMAIN) -> dict[str, Any]:
    violations = []
    equalities = 0
    admissible = 0
    evaluations = 0
    noncommuting = 0
    witnesses_ok = []
    for d in spec.dimensions:
        mats = _prep_matrices(d, spec)
        psd_P = [m for m in mats if m["psd"]]
        for Pinfo in psd_P:
            P = Pinfo["M"]
            r = Pinfo["rank"]
            for Qinfo in mats:
                Q = Qinfo["M"]
                admissible += 1
                b = Qinfo["n_plus"]
                evaluations += 1
                if P * Q != Q * P:
                    noncommuting += 1
                ok = inequality_holds(P, Q, r, b)
                if not ok:
                    violations.append(
                        {
                            "d": d,
                            "P": Pinfo["as_list"],
                            "Q": Qinfo["as_list"],
                            "r": r,
                            "b": b,
                        }
                    )
                elif equality_case(P, Q, r, b):
                    equalities += 1
                    if len(witnesses_ok) < 3:
                        witnesses_ok.append({"d": d, "r": r, "b": b})
    return {
        "domain": {
            "name": spec.name,
            "dimensions": list(spec.dimensions),
            "diag_values": list(spec.diag_values),
            "offdiag_values": list(spec.offdiag_values),
            "description": spec.description,
        },
        "admissible_pairs": admissible,
        "inequality_evaluations": evaluations,
        "violations": len(violations),
        "violation_witnesses": violations[:5],
        "equalities": equalities,
        "noncommuting": noncommuting,
        "pass": len(violations) == 0,
    }


def corrupted_inequalities() -> list[dict[str, Any]]:
    """Four deliberately modified inequalities; each should admit a counterexample on the domain."""

    def eval_mod(name, pred) -> dict[str, Any]:
        counterexamples = []
        checked = 0
        for d in DEFAULT_DOMAIN.dimensions:
            mats = _prep_matrices(d, DEFAULT_DOMAIN)
            psd_P = [m for m in mats if m["psd"]]
            for Pinfo in psd_P:
                P = Pinfo["M"]
                r = Pinfo["rank"]
                for Qinfo in mats:
                    Q = Qinfo["M"]
                    b = Qinfo["n_plus"]
                    checked += 1
                    if not pred(P, Q, r, b):
                        counterexamples.append(
                            {
                                "d": d,
                                "P": Pinfo["as_list"],
                                "Q": Qinfo["as_list"],
                                "r": r,
                                "b": b,
                            }
                        )
        return {
            "name": name,
            "checked": checked,
            "counterexamples": len(counterexamples),
            "rejected": len(counterexamples) > 0,
            "witnesses": counterexamples[:3],
        }

    # Modified forms that drop terms / wrong constants — should fail on some PSD pairs
    mods = [
        (
            "drop_hs_term",
            lambda P, Q, r, b: sp.Integer(r) >= sp.simplify(2 * sp.trace(P) + 4 * sp.trace(Q) - 4 * b),
        ),
        (
            "wrong_trace_coeff_on_P",
            lambda P, Q, r, b: sp.Integer(r)
            >= sp.simplify(3 * sp.trace(P) + 4 * sp.trace(Q) - 4 * b - hs_norm_sq(P + Q)),
        ),
        (
            "omit_inertia_correction",
            lambda P, Q, r, b: sp.Integer(r)
            >= sp.simplify(2 * sp.trace(P) + 4 * sp.trace(Q) - hs_norm_sq(P + Q)),
        ),
        (
            "flip_hs_sign",
            lambda P, Q, r, b: sp.Integer(r)
            >= sp.simplify(2 * sp.trace(P) + 4 * sp.trace(Q) - 4 * b + hs_norm_sq(P + Q)),
        ),
    ]
    return [eval_mod(name, pred) for name, pred in mods]


def r_psi_closed_form_mt():
    """R(ψ_MT) = 1/2 + (1/√2) cot(1/√2)."""
    return sp.Rational(1, 2) + (1 / sp.sqrt(2)) * sp.cot(1 / sp.sqrt(2))


def r_psi_numeric(psi, prec: int = 80) -> mp.mpf:
    """Numerically integrate Eq. (5.13) for a given even window ψ on [-1/2,1/2].

    The double integral with |u-v| is split into u>v and u<v regions to avoid
    the non-smooth diagonal that degrades naive nested quadrature.
    """
    mp.prec = prec
    half = mp.mpf("0.5")

    int_psi2 = mp.quad(lambda u: psi(u) ** 2, [-half, half])
    int_psi = mp.quad(lambda u: psi(u), [-half, half])

    # 2 * ∫∫_{u>v} (u-v) ψ(u)ψ(v) du dv
    def inner_lower(u):
        return mp.quad(lambda v: (u - v) * psi(u) * psi(v), [-half, u])

    double = 2 * mp.quad(inner_lower, [-half, half])
    return (int_psi2 + double) / (int_psi**2)


def psi_mt(u):
    """Montgomery–Taylor window: ψ(u)=cos(√2 u) on [-1/2,1/2] (as used in the manuscript proof sketch)."""
    return mp.cos(mp.sqrt(2) * u)


def psi0(u):
    return mp.mpf(1)


def reconstruct_constants(prec: int = 80) -> dict[str, Any]:
    mp.prec = prec
    R0 = r_psi_numeric(psi0, prec=prec)
    Rmt = r_psi_numeric(psi_mt, prec=prec)
    closed = r_psi_closed_form_mt()
    closed_num = mp.mpf(sp.N(closed, prec // 3 + 10))
    simple_lb = 2 - Rmt
    distinct_lb = (3 - Rmt) / 2
    return {
        "precision_bits": prec,
        "R_psi0_numeric": str(R0),
        "R_psi0_expected": "4/3",
        "R_psi0_error": str(abs(R0 - mp.mpf("4") / 3)),
        "R_psiMT_numeric": str(Rmt),
        "R_psiMT_closed_form": str(closed),
        "R_psiMT_closed_numeric": str(closed_num),
        "R_psiMT_abs_error": str(abs(Rmt - closed_num)),
        "simple_critical_line_LB": str(simple_lb),
        "distinct_zeros_LB": str(distinct_lb),
        "simple_critical_line_LB_percent": str(simple_lb * 100),
        "distinct_zeros_LB_percent": str(distinct_lb * 100),
    }
