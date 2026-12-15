#!/usr/bin/env python3
"""Fetch AlphaEvolve notebook / arXiv PDF and extract kissing vectors."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.common import download, load_json, sha256_bytes, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent
CACHE = HERE / "inputs" / "cache"


def _kissing():
    path = HERE / "kissing.py"
    spec = importlib.util.spec_from_file_location("b002_kissing", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b002_kissing"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    sources = load_json(HERE / "sources.json")
    CACHE.mkdir(parents=True, exist_ok=True)
    records = []
    nb_path = None
    for src in sources["sources"]:
        url = src["url"]
        name = url.rstrip("/").split("/")[-1]
        dest = CACHE / name
        digest = download(url, dest, expected_sha256=src.get("sha256"))
        records.append({"role": src.get("role"), "url": url, "path": str(dest.relative_to(HERE)), "sha256": digest})
        print(f"OK {name}")
        if name.endswith(".ipynb"):
            nb_path = dest

    assert nb_path is not None
    kissing = _kissing()
    vectors = kissing.extract_vectors_from_notebook(nb_path)
    out = HERE / "inputs" / "kissing_vectors.json"
    payload = json.dumps(vectors, separators=(",", ":")).encode()
    expected = sources.get("derived_artifact", {}).get("sha256")
    digest = sha256_bytes(payload)
    if expected and digest != expected:
        # Still write, but fail — extraction must be stable
        out.write_bytes(payload)
        print(f"Derived SHA mismatch: expected {expected}, got {digest}", file=sys.stderr)
        return 1
    out.write_bytes(payload)
    print(f"extracted {len(vectors)} vectors sha256={digest}")
    write_json(HERE / "inputs" / "fetch_manifest.json", {"sources": records, "derived_sha256": digest})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
