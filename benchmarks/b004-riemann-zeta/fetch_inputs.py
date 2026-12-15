#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.common import download, load_json, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "inputs" / "cache"


def main() -> int:
    sources = load_json(HERE / "sources.json")
    CACHE.mkdir(parents=True, exist_ok=True)
    records = []
    for src in sources["sources"]:
        url = src["url"]
        name = "riemann_zeta.pdf"
        dest = CACHE / name
        digest = download(url, dest, expected_sha256=src.get("sha256"))
        records.append({"role": src.get("role"), "url": url, "sha256": digest, "path": str(dest.relative_to(HERE))})
        print(f"OK {name} sha256={digest}")
    write_json(
        HERE / "inputs" / "fetch_manifest.json",
        {"sources": records, "domain_note": sources.get("domain_note")},
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
