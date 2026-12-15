#!/usr/bin/env python3
"""Exact verification of the dim-11 kissing construction."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.common import base_result, load_json, timed, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent


def _kissing():
    path = HERE / "kissing.py"
    spec = importlib.util.spec_from_file_location("b002_kissing", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b002_kissing"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    vec_path = HERE / "inputs" / "kissing_vectors.json"
    if not vec_path.exists():
        print("Run fetch_inputs.py first", file=sys.stderr)
        return 2
    kissing = _kissing()
    sources = load_json(HERE / "sources.json")
    with timed() as tmeta:
        vectors = kissing.load_vectors(vec_path)
        basic = kissing.basic_checks(vectors)
        pairwise = kissing.verify_pairwise(vectors)
        angular = kissing.angular_inner_product_check(vectors)

    ok = (
        basic["count"] == 593
        and basic["uniform_dimension_11"]
        and basic["unique"]
        and basic["all_nonzero"]
        and pairwise["valid"]
        and pairwise["pair_count"] == 593 * 592 // 2
    )
    verdict = "EXACT_IDENTITY_VERIFIED" if ok else "REPRODUCTION_FAILED"

    result = base_result(
        benchmark_id="B002",
        version="0.1.0",
        claim="593 integer vectors in dimension 11 form a valid kissing construction: K(11) ≥ 593.",
        organization="Google DeepMind",
        scope="Exact finite-construction verification. Not a proof of optimality of K(11).",
        verdict=verdict,
        primary_urls=[s["url"] for s in sources["sources"]],
        provenance={
            "sources": sources["sources"],
            "derived_vectors": "inputs/kissing_vectors.json",
            "assumptions": [
                "AlphaEvolve lemma: min||x-y||^2 >= max||x||^2 and 0 not in C implies kissing lower bound |C|",
                "Exact integer arithmetic throughout",
            ],
            "arithmetic": "Python int",
        },
        limitations=[
            "Establishes only K(11) ≥ 593 for this construction",
            "Does not claim optimality",
            "MCE runtime not executed",
        ],
        metrics={**tmeta, "safety_margin": pairwise.get("safety_margin")},
        tests={
            "basic": basic,
            "pairwise": {
                "pair_count": pairwise["pair_count"],
                "valid": pairwise["valid"],
                "violation_count": len(pairwise["violations"]),
                "min_squared_distance": pairwise["min_squared_distance"],
                "max_squared_norm": pairwise["max_squared_norm"],
                "closest_pair": pairwise["closest_pair"],
                "safety_margin": pairwise["safety_margin"],
            },
            "angular": {
                "checked_pairs": angular["checked_pairs"],
                "angular_violations": angular["angular_violations"],
            },
        },
    )
    write_json(HERE / "results" / "verify.json", result)
    print(
        f"verdict={verdict} n={basic['count']} pairs={pairwise['pair_count']} "
        f"safety={pairwise['safety_margin']} angular_viol={angular['angular_violations']}"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
