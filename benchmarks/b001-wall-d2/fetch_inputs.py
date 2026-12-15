#!/usr/bin/env python3
"""Fetch and checksum primary sources for B001."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.common import download, load_json, sha256_file, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "inputs" / "cache"


def main() -> int:
    sources = load_json(HERE / "sources.json")
    CACHE.mkdir(parents=True, exist_ok=True)
    records = []
    for src in sources["sources"]:
        url = src["url"]
        name = url.rstrip("/").split("/")[-1]
        dest = CACHE / name
        expected = src.get("sha256")
        digest = download(url, dest, expected_sha256=expected)
        records.append(
            {
                "role": src.get("role"),
                "url": url,
                "path": str(dest.relative_to(HERE)),
                "sha256": digest,
                "bytes": dest.stat().st_size,
                "sha256_verified": expected is None or digest == expected,
            }
        )
        print(f"OK {name} sha256={digest}")
    write_json(HERE / "inputs" / "fetch_manifest.json", {"sources": records})
    # Also record latex sha if present
    tex = CACHE / "04-construction.tex"
    if tex.exists():
        print("latex", sha256_file(tex))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
