#!/usr/bin/env python3
"""Run fetch/verify/adversarial(/animate) for all benchmarks."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BENCHMARKS = [
    "b001-wall-d2",
    "b002-kissing-number",
    "b003-matrix-multiplication",
    "b004-riemann-zeta",
]


def run(script: Path) -> int:
    print(f"\n=== {script.relative_to(ROOT)} ===")
    proc = subprocess.run([sys.executable, str(script)], cwd=ROOT)
    return proc.returncode


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="Run unit tests + B001 full (bounded)")
    ap.add_argument("--full", action="store_true", help="Run all benchmarks end-to-end")
    ap.add_argument("--animate", action="store_true", help="Also generate GIFs")
    ap.add_argument("--benchmark", choices=BENCHMARKS, help="Run a single benchmark")
    args = ap.parse_args()
    if not args.smoke and not args.full and not args.benchmark:
        args.full = True

    rc = 0
    if args.smoke:
        # pytest unit tests
        r = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT)
        rc |= r.returncode
        # B001 only for smoke e2e (no large downloads required beyond PDF)
        for step in ("fetch_inputs.py", "verify.py", "adversarial.py"):
            rc |= run(ROOT / "benchmarks" / "b001-wall-d2" / step)
        if args.animate:
            rc |= run(ROOT / "benchmarks" / "b001-wall-d2" / "animate.py")
        return rc

    targets = [args.benchmark] if args.benchmark else BENCHMARKS
    for slug in targets:
        base = ROOT / "benchmarks" / slug
        for step in ("fetch_inputs.py", "verify.py", "adversarial.py"):
            code = run(base / step)
            rc |= code
            if code != 0:
                print(f"STOP {slug} at {step} with code {code}", file=sys.stderr)
                break
        else:
            if args.animate:
                rc |= run(base / "animate.py")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
