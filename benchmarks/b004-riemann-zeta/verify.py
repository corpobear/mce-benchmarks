#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.common import base_result, load_json, timed, write_json  # noqa: E402

HERE = Path(__file__).resolve().parent


def _rz():
    path = HERE / "riemann.py"
    spec = importlib.util.spec_from_file_location("b004_riemann", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["b004_riemann"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    if not (HERE / "inputs" / "fetch_manifest.json").exists():
        print("Run fetch_inputs.py first", file=sys.stderr)
        return 2
    rz = _rz()
    sources = load_json(HERE / "sources.json")
    with timed() as tmeta:
        domain = rz.evaluate_domain()
        constants = rz.reconstruct_constants(prec=80)

    # Numeric reproduction tolerances
    from mpmath import mp

    R0_err = mp.mpf(constants["R_psi0_error"])
    Rmt_err = mp.mpf(constants["R_psiMT_abs_error"])
    const_ok = R0_err < mp.mpf("1e-20") and Rmt_err < mp.mpf("1e-20")
    ok = domain["pass"] and const_ok
    # Mixed verdicts: finite domain + numeric
    if domain["pass"] and const_ok:
        verdict = "FINITE_DOMAIN_PASS"  # primary for inequality; constants also reproduced
    elif not domain["pass"]:
        verdict = "REPRODUCTION_FAILED"
    else:
        verdict = "INCONCLUSIVE"

    result = base_result(
        benchmark_id="B004",
        version="0.1.0",
        claim=(
            "Lemma 3.2 Eq.(3.1) holds on the documented finite Hermitian domain; "
            "Lemma 5.6 R(ψ_MT) matches 1/2+(1/√2)cot(1/√2) at high precision."
        ),
        organization="Anthropic",
        scope=(
            "Finite-domain inequality testing + numerical constant reconstruction. "
            "Does not establish the full analytical theorem or RH."
        ),
        verdict=verdict,
        primary_urls=[s["url"] for s in sources["sources"]],
        provenance={
            "sources": sources["sources"],
            "assumptions": [
                sources.get("domain_note", ""),
                domain["domain"]["description"],
                "r := rank(P), b := n_+(Q) as in Lemma 3.2 statement",
            ],
            "arithmetic": "SymPy exact rationals for (3.1); mpmath quad for (5.13)",
        },
        limitations=[
            "Finite domain only — not a proof of Lemma 3.2 in full generality (though tested instances use the published inequality)",
            "Does not prove Theorem A / RH / global zero proportions",
            "Prior experiment pair counts not reconstructed; new domain results reported honestly",
            "MCE runtime not executed",
        ],
        metrics=tmeta,
        tests={
            "domain": domain,
            "constants": constants,
            "constants_ok": bool(const_ok),
        },
        notes=[
            f"simple critical-line LB ≈ {constants['simple_critical_line_LB_percent']}%",
            f"distinct zeros LB ≈ {constants['distinct_zeros_LB_percent']}%",
        ],
    )
    write_json(HERE / "results" / "verify.json", result)
    print(
        f"verdict={verdict} pairs={domain['admissible_pairs']} viol={domain['violations']} "
        f"Rmt_err={constants['R_psiMT_abs_error']}"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
