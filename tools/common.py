"""Common helpers for fetch, verify, results, and environment reporting."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

REPO_ROOT = Path(__file__).resolve().parents[1]

VERDICTS = {
    "EXACT_IDENTITY_VERIFIED",
    "FINITE_DOMAIN_PASS",
    "NUMERICALLY_REPRODUCED",
    "COUNTEREXAMPLE_FOUND",
    "INCONCLUSIVE",
    "UNSUPPORTED",
    "REPRODUCTION_FAILED",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def download(url: str, dest: Path, expected_sha256: str | None = None, timeout: int = 120) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and expected_sha256:
        digest = sha256_file(dest)
        if digest == expected_sha256:
            return digest
    req = urllib.request.Request(url, headers={"User-Agent": "mce-benchmarks/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    digest = sha256_bytes(data)
    if expected_sha256 and digest != expected_sha256:
        raise ValueError(
            f"SHA-256 mismatch for {url}: expected {expected_sha256}, got {digest}"
        )
    dest.write_bytes(data)
    return digest


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def git_commit(repo: Path = REPO_ROOT) -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, stderr=subprocess.DEVNULL, text=True
        )
        return out.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def environment_info() -> dict[str, Any]:
    info: dict[str, Any] = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "cpu_count": os.cpu_count(),
    }
    try:
        import numpy

        info["numpy"] = numpy.__version__
    except Exception:
        pass
    try:
        import sympy

        info["sympy"] = sympy.__version__
    except Exception:
        pass
    try:
        import mpmath

        info["mpmath"] = mpmath.__version__
    except Exception:
        pass
    return info


@contextmanager
def timed() -> Iterator[dict[str, Any]]:
    start = time.perf_counter()
    meta: dict[str, Any] = {}
    try:
        yield meta
    finally:
        meta["wall_seconds"] = round(time.perf_counter() - start, 6)


def base_result(
    *,
    benchmark_id: str,
    version: str,
    claim: str,
    organization: str,
    scope: str,
    verdict: str,
    provenance: dict[str, Any],
    limitations: list[str],
    primary_urls: list[str] | None = None,
    metrics: dict[str, Any] | None = None,
    tests: dict[str, Any] | None = None,
    adversarial: dict[str, Any] | None = None,
    witnesses: list[Any] | None = None,
    notes: list[str] | None = None,
    environment: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if verdict not in VERDICTS:
        raise ValueError(f"Unknown verdict: {verdict}")
    prov = dict(provenance)
    prov.setdefault("repo_commit", git_commit())
    return {
        "benchmark_id": benchmark_id,
        "version": version,
        "claim": claim,
        "organization": organization,
        "scope": scope,
        "verdict": verdict,
        "mce_runtime_eval": "NOT_RUN",
        "primary_urls": primary_urls or [],
        "provenance": prov,
        "environment": environment or environment_info(),
        "metrics": metrics or {},
        "tests": tests or {},
        "adversarial": adversarial or {},
        "witnesses": witnesses or [],
        "limitations": limitations,
        "notes": notes or [],
        "standalone_reference": True,
        "not_mce_runtime": True,
    }
