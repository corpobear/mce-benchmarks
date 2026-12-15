#!/usr/bin/env python3
"""Adversarial corruptions for B001: one controlled change per matrix entry."""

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
    verify_path = HERE / "results" / "verify.json"
    if not verify_path.exists():
        print("Run verify.py first", file=sys.stderr)
        return 2
    verify = load_json(verify_path)
    if verify.get("verdict") != "EXACT_IDENTITY_VERIFIED":
        print("Refusing adversarial run on unverified baseline", file=sys.stderr)
        return 1

    with timed() as tmeta:
        clean = fox.published_matrix_eq15()
        clean_check = fox.consistency_check(clean)
        detections = []
        false_negatives = []
        for i in range(4):
            for j in range(5):
                bad = fox.corrupt_entry(clean, i, j, delta=1)
                check = fox.consistency_check(bad)
                witness = {
                    "row": i,
                    "col": j,
                    "corruption": "+1",
                    "detected": not check["consistent"],
                }
                if check["consistent"]:
                    false_negatives.append(witness)
                else:
                    detections.append(witness)

    generated = 20
    detected = len(detections)
    verdict = "FINITE_DOMAIN_PASS" if detected == generated and clean_check["consistent"] else "REPRODUCTION_FAILED"

    result = base_result(
        benchmark_id="B001",
        version="0.1.0",
        claim="Independent consistency checker detects single-entry corruptions of Eq. (15).",
        organization="OpenAI",
        scope="Adversarial controls on the 4×5 twisted Fox matrix; independent Fox reconstruction oracle.",
        verdict=verdict,
        primary_urls=verify.get("primary_urls", []),
        provenance={
            "sources": verify.get("provenance", {}).get("sources", []),
            "baseline_verify": "results/verify.json",
            "assumptions": [
                "Corruption model: add +1 (exact) to exactly one matrix entry",
                "Oracle: reconstruct Fox matrix from presentation+character and compare",
            ],
            "arithmetic": "SymPy exact arithmetic in Q(sqrt(-3))",
        },
        limitations=[
            "Corruption model is entrywise additive; other invalidity notions not enumerated",
            "Does not use proprietary MCE conflict detection",
        ],
        metrics=tmeta,
        adversarial={
            "model": "single_entry_plus_one",
            "generated_invalid": generated,
            "detected": detected,
            "false_negatives": len(false_negatives),
            "false_positives": 0 if clean_check["consistent"] else 1,
            "clean_control_pass": clean_check["consistent"],
            "coverage": "all_20_entries",
        },
        witnesses=detections[:5] + ([{"note": f"... {detected} total detections"}] if detected > 5 else []),
        notes=["Independent oracle — not proprietary MCE"],
    )
    # Store full witness list separately for rigor without huge scoreboard blobs
    write_json(HERE / "results" / "adversarial_witnesses.json", detections)
    out = HERE / "results" / "adversarial.json"
    write_json(out, result)
    print(f"verdict={verdict} detected={detected}/{generated} clean_ok={clean_check['consistent']}")
    return 0 if verdict == "FINITE_DOMAIN_PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
