#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import sys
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


def main() -> int:
    path = HERE / "inputs" / "decomposition_444.json"
    if not path.exists():
        print("Run fetch_inputs.py first", file=sys.stderr)
        return 2
    mm = _mm()
    sources = load_json(HERE / "sources.json")
    with timed() as tmeta:
        factors = mm.load_factors_json(path)
        shapes = mm.factor_shapes(factors)
        ncoeff = mm.count_coeffs(factors)
        T = mm.reconstruct_tensor_scaled(factors)
        cmp_ = mm.compare_to_canonical(T)
    ok = shapes == [[16, 48], [16, 48], [16, 48]] and ncoeff == 2304 and cmp_["correct"]
    verdict = "EXACT_IDENTITY_VERIFIED" if ok else "REPRODUCTION_FAILED"
    result = base_result(
        benchmark_id="B003",
        version="0.1.0",
        claim="Published rank-48 factors reconstruct the canonical <4,4,4> matrix-multiplication tensor exactly.",
        organization="Google DeepMind",
        scope="Exact verification of supplied decomposition. No speed or global-rank optimality claims.",
        verdict=verdict,
        primary_urls=[s["url"] for s in sources["sources"]],
        provenance={
            "sources": sources["sources"],
            "assumptions": [
                "Factor entries are half-integer complex; scaled by 2 to Gaussian integers",
                "Tensor reconstruction via sum of rank-one outer products",
            ],
            "arithmetic": "Scaled Gaussian integers (Python int)",
        },
        limitations=[
            "Does not claim R(<4,4,4>)=48 globally",
            "Does not claim runtime superiority",
            "MCE runtime not executed",
        ],
        metrics=tmeta,
        tests={
            "shapes": shapes,
            "coefficient_count": ncoeff,
            "tensor_entries_matched": cmp_["matches"],
            "tensor_entries_total": cmp_["total"],
            "mismatches_sample": cmp_["mismatches"],
            "residual_zero": cmp_["correct"],
        },
    )
    write_json(HERE / "results" / "verify.json", result)
    print(f"verdict={verdict} matches={cmp_['matches']}/{cmp_['total']} coeffs={ncoeff}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
