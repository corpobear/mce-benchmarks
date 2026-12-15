# MCE Benchmarks Scoreboard

Standalone reference verifications. **Proprietary MCE runtime: NOT_RUN.**

| ID | Org | Verdict | Adversarial | MCE |
| --- | --- | --- | --- | --- |
| B001 | OpenAI | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS | NOT_RUN |
| B002 | Google DeepMind | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS | NOT_RUN |
| B003 | Google DeepMind | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS | NOT_RUN |
| B004 | Anthropic | FINITE_DOMAIN_PASS | FINITE_DOMAIN_PASS | NOT_RUN |

## Reproduction

### B001
- Scope: Exact algebraic verification of Eq. (15)–(16) over Q(ω), ω²+ω+1=0. Does not prove the full topological D(2) counterexample.
- `python benchmarks/b001-wall-d2/fetch_inputs.py`
- `python benchmarks/b001-wall-d2/verify.py`
- `python benchmarks/b001-wall-d2/adversarial.py`

### B002
- Scope: Exact finite-construction verification. Not a proof of optimality of K(11).
- `python benchmarks/b002-kissing-number/fetch_inputs.py`
- `python benchmarks/b002-kissing-number/verify.py`
- `python benchmarks/b002-kissing-number/adversarial.py`

### B003
- Scope: Exact verification of supplied decomposition. No speed or global-rank optimality claims.
- `python benchmarks/b003-matrix-multiplication/fetch_inputs.py`
- `python benchmarks/b003-matrix-multiplication/verify.py`
- `python benchmarks/b003-matrix-multiplication/adversarial.py`

### B004
- Scope: Finite-domain inequality testing + numerical constant reconstruction. Does not establish the full analytical theorem or RH.
- `python benchmarks/b004-riemann-zeta/fetch_inputs.py`
- `python benchmarks/b004-riemann-zeta/verify.py`
- `python benchmarks/b004-riemann-zeta/adversarial.py`

