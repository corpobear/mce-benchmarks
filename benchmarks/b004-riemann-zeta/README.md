# B004 — Anthropic: Riemann zeta zero proportions (finite checks)

## Claims under test

1. **Lemma 3.2 / Eq. (3.1)** rank–trace inequality on a documented finite domain of Hermitian matrices.
2. **Lemma 5.6 / Eq. (5.13)** window constant \(R(\psi_{MT})\) via high-precision integration vs closed form.

## Domain note

The previously reported 569025-pair domain is **not** reconstructible from the public brief. This benchmark defines a **new** documented domain and reports its actual results (no tuning to prior counts).

## Scope

Finite-domain inequality testing + numerical constant reconstruction. **Does not** prove the full analytic theorem or the Riemann hypothesis.

## Run

```bash
python benchmarks/b004-riemann-zeta/fetch_inputs.py
python benchmarks/b004-riemann-zeta/verify.py
python benchmarks/b004-riemann-zeta/adversarial.py
python benchmarks/b004-riemann-zeta/animate.py
```
