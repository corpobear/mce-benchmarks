# B002 — Google DeepMind: Kissing number in dimension 11

## Claim

A published set of 593 integer vectors in dimension 11 yields a valid kissing configuration after normalization, establishing \(K(11)\ge 593\).

## Scope

Exact verification of the finite construction (dimension, uniqueness, nonzero norms, pairwise geometric constraints). **Not** a proof that 593 is optimal.

## Run

```bash
python benchmarks/b002-kissing-number/fetch_inputs.py
python benchmarks/b002-kissing-number/verify.py
python benchmarks/b002-kissing-number/adversarial.py
python benchmarks/b002-kissing-number/animate.py
```
