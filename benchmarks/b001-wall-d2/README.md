# B001 — OpenAI: Wall's D(2) problem (twisted Fox matrix)

## Claim under test

From OpenAI Math preprint *A Counterexample to Wall's D(2) Problem* (2026-10-06): the twisted cellular boundary matrix obtained by Fox differentiation of the five-generator / four-relator presentation, evaluated at the stated character valued in cube roots of unity, equals Equation (15); a specified 4×4 minor is nonzero (Equation (16)).

## Scope

Exact reconstruction and comparison of the 4×5 matrix over \(\mathbb{Q}(\omega)\) with \(\omega^2+\omega+1=0\). This does **not** establish the full D(2) counterexample theorem, homotopy type claims, or any MCE execution.

## Run

```bash
python benchmarks/b001-wall-d2/fetch_inputs.py
python benchmarks/b001-wall-d2/verify.py
python benchmarks/b001-wall-d2/adversarial.py
python benchmarks/b001-wall-d2/animate.py
```

## Notes

Primary-source extraction is mandatory. Conversation-supplied matrices are not authoritative.
