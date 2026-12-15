#!/usr/bin/env python3
"""Generate scoreboard markdown + results/summary.json from benchmark outputs."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.common import write_json  # noqa: E402

BENCHMARKS = [
    "b001-wall-d2",
    "b002-kissing-number",
    "b003-matrix-multiplication",
    "b004-riemann-zeta",
]


def main() -> int:
    rows = []
    for slug in BENCHMARKS:
        base = ROOT / "benchmarks" / slug
        verify_path = base / "results" / "verify.json"
        adv_path = base / "results" / "adversarial.json"
        if not verify_path.exists():
            rows.append({"slug": slug, "status": "MISSING"})
            continue
        verify = json.loads(verify_path.read_text())
        adv = json.loads(adv_path.read_text()) if adv_path.exists() else {}
        rows.append(
            {
                "benchmark_id": verify.get("benchmark_id"),
                "slug": slug,
                "organization": verify.get("organization"),
                "scope": verify.get("scope"),
                "verdict": verify.get("verdict"),
                "adversarial_verdict": adv.get("verdict"),
                "adversarial": adv.get("adversarial", {}),
                "mce_runtime_eval": "NOT_RUN",
                "primary_urls": verify.get("primary_urls", []),
                "limitations": verify.get("limitations", []),
                "reproduce": [
                    f"python benchmarks/{slug}/fetch_inputs.py",
                    f"python benchmarks/{slug}/verify.py",
                    f"python benchmarks/{slug}/adversarial.py",
                ],
            }
        )

    write_json(ROOT / "results" / "summary.json", {"benchmarks": rows})

    lines = [
        "# MCE Benchmarks Scoreboard",
        "",
        "Standalone reference verifications. **Proprietary MCE runtime: NOT_RUN.**",
        "",
        "| ID | Org | Verdict | Adversarial | MCE |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        if r.get("status") == "MISSING":
            lines.append(f"| {r['slug']} | — | MISSING | — | NOT_RUN |")
            continue
        adv = r.get("adversarial_verdict", "—")
        lines.append(
            f"| {r.get('benchmark_id')} | {r.get('organization')} | {r.get('verdict')} | {adv} | NOT_RUN |"
        )
    lines.extend(["", "## Reproduction", ""])
    for r in rows:
        if r.get("status") == "MISSING":
            continue
        lines.append(f"### {r.get('benchmark_id')}")
        lines.append(f"- Scope: {r.get('scope')}")
        for cmd in r.get("reproduce", []):
            lines.append(f"- `{cmd}`")
        lines.append("")
    out = ROOT / "docs" / "SCOREBOARD.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out}")
    print(f"wrote {ROOT / 'results' / 'summary.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
