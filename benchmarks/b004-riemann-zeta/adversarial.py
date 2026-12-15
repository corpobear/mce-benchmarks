#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.common import base_result, load_json, timed, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent


def _rz():
    path = HERE / "riemann.py"
    spec = importlib.util.spec_from_file_location("b004_riemann", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b004_riemann"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    verify_path = HERE / "results" / "verify.json"
    if not verify_path.exists():
        print("Run verify.py first", file=sys.stderr)
        return 2
    verify = load_json(verify_path)
    if verify.get("verdict") not in {"FINITE_DOMAIN_PASS", "EXACT_IDENTITY_VERIFIED", "NUMERICALLY_REPRODUCED"}:
        print("Baseline not verified", file=sys.stderr)
        return 1
    rz = _rz()
    with timed() as tmeta:
        mods = rz.corrupted_inequalities()
    all_rejected = all(m["rejected"] for m in mods)
    total_ce = sum(m["counterexamples"] for m in mods)
    verdict = "FINITE_DOMAIN_PASS" if all_rejected else "REPRODUCTION_FAILED"
    result = base_result(
        benchmark_id="B004",
        version="0.1.0",
        claim="Four deliberately modified inequalities are rejected with explicit counterexample witnesses.",
        organization="Anthropic",
        scope="Adversarial modifications of Eq. (3.1) on the same documented domain.",
        verdict=verdict,
        primary_urls=verify.get("primary_urls", []),
        provenance={
            "sources": verify.get("provenance", {}).get("sources", []),
            "assumptions": ["Same domain as verify.py", "Modified inequalities are not claimed by the manuscript"],
            "arithmetic": "SymPy exact",
        },
        limitations=["Counterexample counts are domain-specific and not comparable to prior unreproducible domains"],
        metrics=tmeta,
        adversarial={
            "modified_inequalities": mods,
            "all_rejected": all_rejected,
            "total_counterexamples": total_ce,
            "per_inequality_counts": [m["counterexamples"] for m in mods],
        },
        witnesses=[m["witnesses"][0] for m in mods if m["witnesses"]],
    )
    write_json(HERE / "results" / "adversarial.json", result)
    print(f"verdict={verdict} counts={[m['counterexamples'] for m in mods]} total={total_ce}")
    return 0 if all_rejected else 1


if __name__ == "__main__":
    raise SystemExit(main())
