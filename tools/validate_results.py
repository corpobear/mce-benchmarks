#!/usr/bin/env python3
"""Validate result JSON files against the schema (lightweight structural check)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "benchmark_id",
    "version",
    "claim",
    "verdict",
    "mce_runtime_eval",
    "limitations",
    "provenance",
}
VERDICTS = {
    "EXACT_IDENTITY_VERIFIED",
    "FINITE_DOMAIN_PASS",
    "NUMERICALLY_REPRODUCED",
    "COUNTEREXAMPLE_FOUND",
    "INCONCLUSIVE",
    "UNSUPPORTED",
    "REPRODUCTION_FAILED",
}


def main() -> int:
    paths = sorted((ROOT / "benchmarks").glob("*/results/*.json"))
    if not paths:
        print("No result JSON found", file=sys.stderr)
        return 1
    errors = 0
    for path in paths:
        if path.name.endswith("_witnesses.json"):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        missing = REQUIRED - set(data)
        if missing:
            print(f"{path}: missing {missing}")
            errors += 1
            continue
        if data["verdict"] not in VERDICTS:
            print(f"{path}: bad verdict {data['verdict']}")
            errors += 1
        if data.get("mce_runtime_eval") != "NOT_RUN":
            print(f"{path}: mce_runtime_eval must be NOT_RUN")
            errors += 1
        print(f"OK {path.relative_to(ROOT)} verdict={data['verdict']}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
