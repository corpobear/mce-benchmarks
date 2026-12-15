# Scientific Integrity Policy

This repository publishes independently reproducible reference computations and adversarial mathematical tests. Scientific integrity takes priority over marketing value.

## Hard rules

1. **No fabricated results.** Every published numerical or algebraic outcome must come from an executed computation in this repository (or an explicitly labeled external oracle). Missing data is recorded as missing, not invented.
2. **Provenance required.** Mathematical inputs must have documented primary-source provenance (URL, version/commit, section/equation, SHA-256). Missing provenance blocks a successful verification verdict.
3. **Numerical agreement ≠ proof.** Exact arithmetic identities and finite-domain checks are not analytic theorems. Scope statements must say so.
4. **Reference ≠ MCE.** Standalone reference implementations here are **not** executions of AxioVect’s proprietary Mathematical Cognition Engine (MCE). Do not describe them as such.
5. **Negative results are first-class.** Failed reproductions, discrepancies, and inconclusive runs are recorded with the same rigor as successes.
6. **No private dependencies.** Benchmarks must run without private AxioVect repositories, services, or credentials, and without LLM inference at execution time.
7. **Prefer exact arithmetic** wherever mathematically applicable. When floating-point or high-precision numerics are used, state precision, domain, and limitations.
8. **Adversarial honesty.** Do not auto-classify every modification as mathematically invalid. Record false positives/negatives when known. Prefer independent oracles.

## Verdict vocabulary

| Verdict | Meaning |
| --- | --- |
| `EXACT_IDENTITY_VERIFIED` | Exact algebraic identity holds under documented arithmetic |
| `FINITE_DOMAIN_PASS` | All checks pass on a documented finite domain |
| `NUMERICALLY_REPRODUCED` | High-precision numeric match within documented tolerance |
| `COUNTEREXAMPLE_FOUND` | Explicit witness falsifies a claimed identity/inequality (as tested) |
| `INCONCLUSIVE` | Execution incomplete or evidence insufficient |
| `UNSUPPORTED` | Claim out of scope or not checkable from available sources |
| `REPRODUCTION_FAILED` | Independent computation disagrees with target claim |

Missing provenance or incomplete execution must not receive a successful verification verdict.

## Authorship of claims

Previously reported numbers in briefs or conversations are **reproduction targets, not authoritative ground truth**. If calculations disagree, publish the actual findings and investigate.
