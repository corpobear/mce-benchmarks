# B003 — Google DeepMind: Rank-48 ⟨4,4,4⟩ matrix multiplication

## Claim

A published rank-48 factorization over \(\tfrac12\mathbb{Z}[i]\) reconstructs the canonical \(16\times16\times16\) matrix-multiplication tensor \(\langle 4,4,4\rangle\).

## Scope

Exact verification of the supplied decomposition. **No** claims of algorithmic speed superiority or that 48 is the global bilinear rank optimum.

## Run

```bash
python benchmarks/b003-matrix-multiplication/fetch_inputs.py
python benchmarks/b003-matrix-multiplication/verify.py
python benchmarks/b003-matrix-multiplication/adversarial.py
python benchmarks/b003-matrix-multiplication/animate.py
```
