#!/usr/bin/env python3
"""Independently reconstruct and verify Wall D(2) Eq. (15)–(16)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.common import base_result, load_json, timed, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent


def _load_fox():
    path = HERE / "fox_matrix.py"
    spec = importlib.util.spec_from_file_location("b001_fox_matrix", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b001_fox_matrix"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    fox = _load_fox()
    sources = load_json(HERE / "sources.json")
    fetch_path = HERE / "inputs" / "fetch_manifest.json"
    if not fetch_path.exists():
        print("Missing fetch_manifest.json — run fetch_inputs.py first", file=sys.stderr)
        return 2

    with timed() as tmeta:
        published = fox.published_matrix_eq15()
        reconstructed = fox.reconstruct_fox_matrix()
        cmp_ = fox.compare_matrices(reconstructed, published)
        minor = fox.nonzero_minor_eq16(reconstructed)
        # Character relation sanity (manuscript check); compare via simplify
        from sympy import simplify

        z = fox.ω
        rel_ok = (
            simplify(z - z**4) == 0
            and (-1) == ((-1) ** 3)
            and (-1) == ((-1) ** 13)
            and simplify(z**2 - z**5) == 0
        )

    all_match = cmp_["matches"] == 20 and not cmp_["mismatches"]
    minor_ok = minor["equal"] and minor["nonzero"]
    verdict = (
        "EXACT_IDENTITY_VERIFIED" if all_match and minor_ok and rel_ok else "REPRODUCTION_FAILED"
    )

    result = base_result(
        benchmark_id="B001",
        version="0.1.0",
        claim=(
            "Twisted Fox boundary matrix of the Wall D(2) presentation at the stated "
            "character equals Equation (15); the (x1,a1,x2,s) minor equals Equation (16) "
            "and is nonzero."
        ),
        organization="OpenAI",
        scope=(
            "Exact algebraic verification of Eq. (15)–(16) over Q(ω), ω²+ω+1=0. "
            "Does not prove the full topological D(2) counterexample."
        ),
        verdict=verdict,
        primary_urls=[s["url"] for s in sources["sources"]],
        provenance={
            "sources": sources["sources"],
            "fetch_manifest": str(fetch_path.relative_to(HERE)),
            "assumptions": [
                "Presentation and character transcribed from primary LaTeX/PDF",
                "Fox free differential calculus with evaluation at ρ",
                "ω primitive cube root of unity",
            ],
            "arithmetic": "SymPy exact arithmetic in Q(sqrt(-3))",
            "manuscript_equation": "PDF (15)/(16); LaTeX label eq:fox-matrix / eq:nonzero-minor",
        },
        limitations=[
            "Does not verify the full CW-complex homotopy obstruction beyond the matrix identity",
            "Does not execute proprietary MCE",
            "Topological claims outside Eq. (15)–(16) are out of scope for this benchmark",
        ],
        metrics={**tmeta, "matrix_shape": [4, 5]},
        tests={
            "entry_matches": cmp_["matches"],
            "entry_total": cmp_["entries"],
            "mismatches": cmp_["mismatches"],
            "minor": minor,
            "character_relations_hold": rel_ok,
        },
        notes=[
            "Standalone reference verification — not an MCE runtime evaluation",
            "Primary-source reconstruction; conversation matrices were not reused as ground truth",
        ],
    )
    out = HERE / "results" / "verify.json"
    write_json(out, result)
    print(f"verdict={verdict} matches={cmp_['matches']}/20 minor_ok={minor_ok}")
    print(f"wrote {out}")
    return 0 if verdict == "EXACT_IDENTITY_VERIFIED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
