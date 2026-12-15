#!/usr/bin/env python3
"""Adversarial tests: single-coefficient +0.5 and rank-one term removal."""

from __future__ import annotations

import importlib.util
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.common import base_result, load_json, timed, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent


def _mm():
    path = HERE / "matmul.py"
    spec = importlib.util.spec_from_file_location("b003_matmul", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b003_matmul"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def incremental_residual_nonzero(factors, which: int, i: int, r: int) -> bool:
    """Detect if adding +1 to scaled real part of factors[which][i][r] changes the tensor.

    Change to T[i',j,k] only when i'==i for factor A (which=0), etc.
    """
    A, B, C = factors
    # scaled +1 on real part of selected entry
    if which == 0:
        # affects T[i, j, k] by (1,0)*B[j,r]*C[k,r] with scales: delta(scale2)*B(2)*C(2)=scale8
        for j in range(16):
            for k in range(16):
                # (1,0) * B[j,r] = B[j,r]; then * C[k,r]
                br, bi = B[j][r]
                cr, ci = C[k][r]
                # product B*C at scale 4
                pr, pi = br * cr - bi * ci, br * ci + bi * cr
                if pr != 0 or pi != 0:
                    return True
        return False
    if which == 1:
        for a_i in range(16):
            for k in range(16):
                ar, ai = A[a_i][r]
                cr, ci = C[k][r]
                pr, pi = ar * cr - ai * ci, ar * ci + ai * cr
                if pr != 0 or pi != 0:
                    return True
        return False
    # which == 2
    for a_i in range(16):
        for j in range(16):
            ar, ai = A[a_i][r]
            br, bi = B[j][r]
            pr, pi = ar * br - ai * bi, ar * bi + ai * br
            if pr != 0 or pi != 0:
                return True
    return False


def main() -> int:
    verify_path = HERE / "results" / "verify.json"
    path = HERE / "inputs" / "decomposition_444.json"
    if not verify_path.exists() or not path.exists():
        print("Run fetch+verify first", file=sys.stderr)
        return 2
    verify = load_json(verify_path)
    if verify.get("verdict") != "EXACT_IDENTITY_VERIFIED":
        return 1
    mm = _mm()
    factors = mm.load_factors_json(path)

    with timed() as tmeta:
        # Clean residual
        T0 = mm.reconstruct_tensor_scaled(factors)
        assert mm.compare_to_canonical(T0)["correct"]

        # Single-coeff +0.5 (scaled +1 on real) for all 2304 coeffs via incremental oracle
        detected_coeff = 0
        total_coeff = 0
        # Cross-check a few with full reconstruction
        cross_checks = []
        for which in range(3):
            for i in range(16):
                for r in range(48):
                    total_coeff += 1
                    if incremental_residual_nonzero(factors, which, i, r):
                        detected_coeff += 1
                    # sample full rebuilds
                    if total_coeff in {1, 100, 500, 1000, 2000, 2304}:
                        bad = [ [list(row) for row in mat] for mat in factors ]
                        re, im = bad[which][i][r]
                        bad[which][i][r] = (re + 1, im)
                        Tb = mm.reconstruct_tensor_scaled(tuple(bad))
                        full_bad = not mm.compare_to_canonical(Tb)["correct"]
                        incr = incremental_residual_nonzero(factors, which, i, r)
                        cross_checks.append({"idx": total_coeff, "incremental": incr, "full": full_bad, "agree": incr == full_bad})

        # Remove each of 48 rank-one terms
        removal = []
        for r in range(48):
            reduced = mm.remove_rank_one_term(factors, r)
            Tr = mm.reconstruct_tensor_scaled(reduced)
            bad_count = mm.incorrect_entry_count(Tr)
            removal.append({"term": r, "incorrect_entries": bad_count, "detected": bad_count > 0})
        detected_terms = sum(1 for x in removal if x["detected"])
        dist = Counter(x["incorrect_entries"] for x in removal)

    ok = (
        detected_coeff == 2304
        and detected_terms == 48
        and all(c["agree"] for c in cross_checks)
    )
    verdict = "FINITE_DOMAIN_PASS" if ok else "REPRODUCTION_FAILED"
    result = base_result(
        benchmark_id="B003",
        version="0.1.0",
        claim="Single-coefficient +0.5 corruptions and rank-one removals are detected by exact residual.",
        organization="Google DeepMind",
        scope="Adversarial residual tests on the rank-48 decomposition.",
        verdict=verdict,
        primary_urls=verify.get("primary_urls", []),
        provenance={
            "sources": verify.get("provenance", {}).get("sources", []),
            "assumptions": [
                "Corruption +0.5 on real part of each half-integer coefficient",
                "Incremental residual cross-checked against full reconstruction samples",
            ],
            "arithmetic": "Scaled Gaussian integers",
        },
        limitations=["Does not enumerate all mathematically invalid tensors"],
        metrics=tmeta,
        adversarial={
            "coeff_corruptions_detected": detected_coeff,
            "coeff_corruptions_total": total_coeff,
            "cross_checks": cross_checks,
            "rank_one_removals_detected": detected_terms,
            "incorrect_entry_distribution": {str(k): v for k, v in sorted(dist.items())},
            "removal_details": removal,
        },
    )
    write_json(HERE / "results" / "adversarial.json", result)
    print(f"verdict={verdict} coeffs={detected_coeff}/{total_coeff} terms={detected_terms}/48 dist={dict(dist)}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
