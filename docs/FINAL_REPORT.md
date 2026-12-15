# Final report — MCE Benchmarks B001–B004

Date: 2026-12-15 (Europe/Bratislava)  
Repository: https://github.com/corpobear/mce-benchmarks  
Branch: `cursor/research-b001-b004-reproducibility-935a`  
Positioning: independently reproducible reference verification — **not** proprietary MCE (`mce_runtime_eval: NOT_RUN`).

## Executive summary

All four benchmarks have independently executed reference verifications with adversarial controls and GIFs generated from those results. Scientific integrity was prioritized: discrepancies with prior conversation targets are reported, not tuned away.

## Results

### B001 — OpenAI Wall D(2) twisted Fox matrix

- **Verdict:** `EXACT_IDENTITY_VERIFIED`
- Primary source: OpenAI Math preprint 2026-10-06, Eq. (15)–(16) (PDF + LaTeX)
- Independent Fox reconstruction over \(\mathbb{Q}(\omega)\): **20/20** entry matches
- Minor Eq. (16) nonzero and matching
- Adversarial: **20/20** single-entry `+1` corruptions detected by independent reconstruction oracle
- Out of scope: full topological D(2) theorem

### B002 — DeepMind kissing number dim 11

- **Verdict:** `EXACT_IDENTITY_VERIFIED`
- 593 unique nonzero vectors in 11D; **175,528** pairwise constraints valid
- Exact squared-distance safety margin: **31,644,395,234,955** (matches prior target)
- Angular violations on clean data: **0**
- Adversarial: coordinate **sign-flip** on closest-pair vector → **11/11** detected  
  Angular violations: `[28, 34, 25, 35, 28, 30, 29, 33, 27, 30, 31]`
- Negative control: additive `+1` → **0/11** detections (negligible vs ~1e12 coordinates / ~3e13 margin) — documented, not hidden
- Scope: \(K(11)\ge 593\) finite construction only — not optimality

### B003 — DeepMind rank-48 ⟨4,4,4⟩

- **Verdict:** `EXACT_IDENTITY_VERIFIED`
- 2304 half-integer complex coeffs → scaled Gaussian integers; tensor **4096/4096** exact
- Adversarial: **2304/2304** single-coeff `+0.5` detections; **48/48** rank-one removals detected
- **Discrepancy:** incorrect-entry distribution after term removal is  
  `{256:8, 384:8, 512:8, 768:8, 1024:4, 1536:4, 2048:6, 3072:2}`  
  which **does not** match the brief’s target histogram `(32→384, 48→128, …)`. Actual counts are published; no retuning.
- Scope: supplied decomposition only — no global rank / speed claims

### B004 — Anthropic Riemann zeta lemmas

- **Verdict:** `FINITE_DOMAIN_PASS`
- Prior 569025-pair domain **not reconstructible** → new domain `H_real_symmetric_small_v1` (documented): real symmetric \(d\in\{1,2\}\), diag \(\{-2..2\}\), off-diag \(\{-1,0,1\}\), PSD \(P\)
- Admissible pairs: **1290**; Eq. (3.1) violations: **0**; equalities / noncommuting recorded in JSON
- Four modified inequalities rejected with counterexample counts **`[568, 22, 108, 936]`** (total 1634) — domain-specific; not comparable to prior unreproduced counts
- Lemma 5.6: high-precision split quadrature reproduces \(R(\psi_{MT})\) with **0** abs error vs closed form  
  Simple critical-line LB ≈ **67.250070367941%**; distinct ≈ **83.625035183971%** (matches prior numeric targets)
- Scope: finite-domain + constant reconstruction — **not** full Theorem A / RH

## Blockers / remaining work

- Discrepancies vs prior targets are summarized in the root `README.md` (not only commit messages)
- Anthropic PDF remains fetch-only pending redistribution clarity
- Optional: enlarge B004 domain; optional alternate B002 corruption models for literature comparison
- Future authorized MCE SUT adapter remains **out of this repository**

## Artifacts

- Results: `benchmarks/*/results/verify.json`, `adversarial.json`, `*.gif`
- Scoreboard: `docs/SCOREBOARD.md`, `results/summary.json`
- Audit: `docs/IP_SECURITY_AUDIT.md`
- Checklist: `docs/RELEASE_CHECKLIST.md`
