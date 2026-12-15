# MCE Benchmarks

Open, independently reproducible mathematical verification and acceptance benchmarks associated with [AxioVect](https://axiovect.com)’s Mathematical Cognition Engine (MCE).

Reference implementations here are **not** the proprietary MCE runtime. Every result JSON records `mce_runtime_eval: NOT_RUN`. See [`docs/IP_BOUNDARY.md`](docs/IP_BOUNDARY.md). The scoreboard is generated (`python tools/generate_report.py` → [`docs/SCOREBOARD.md`](docs/SCOREBOARD.md)), not hand-written marketing copy.

## Where this run disagreed with prior published targets

Prior conversation/brief numbers were treated as **reproduction targets, not ground truth**. Do not take our word for agreement — these are the places the independent rerun came out different:

| Benchmark | Prior target | This repository’s result | Why |
| --- | --- | --- | --- |
| **B002** adversarial | Additive `+1` on each of 11 closest-pair coordinates → 11/11 detected; angular violations `[33, 31, 23, 33, 29, 31, 28, 35, 29, 31, 33]` | Additive `+1` → **0/11** detections (negative control). Sign-flip corruption → **11/11** detected with angular violations `[28, 34, 25, 35, 28, 30, 29, 33, 27, 30, 31]` | Integer coordinates are ~10¹² and the squared-distance safety margin is ~3×10¹³; `+1` is geometrically negligible. Sign-flip is the documented adversarial model. |
| **B003** rank-one removal histogram | Incorrect-entry counts: `32→384, 48→128, 64→736, 96→448, 128→320, 192→128, 256→160` | Actual distribution: `{256: 8, 384: 8, 512: 8, 768: 8, 1024: 4, 1536: 4, 2048: 6, 3072: 2}` | Exact residual after zeroing each of 48 terms; histogram not retuned to match the brief. |
| **B004** finite domain | 569025 admissible pairs; adversarial counterexample counts `1080, 1056, 264, 928` (total 3328) | New documented domain `H_real_symmetric_small_v1`: **1290** pairs, 0 Eq.(3.1) violations; modified-inequality counts **`[568, 22, 108, 936]`** (total 1634) | Prior domain was not reconstructible from public provenance; a new domain was defined and its **actual** counts published. |

What **did** match prior targets (for orientation, not as proof of anything else):

- B001: 20/20 Fox-matrix entries; 20/20 single-entry corruptions detected
- B002 verify: 593 vectors, 175528 valid pairs, safety margin `31644395234955`, 0 clean angular violations
- B003 verify: 4096/4096 tensor identity; 2304/2304 coeff corruptions; 48/48 term removals detected
- B004 constants: \(R(\psi_{MT})\) closed-form match; simple-line LB ≈ 67.250070367941%; distinct ≈ 83.625035183971%

Machine-readable evidence: `benchmarks/*/results/verify.json`, `adversarial.json`, and [`results/summary.json`](results/summary.json).

## What this is

- Independent reference checks against published mathematical claims
- Adversarial / consistency controls with documented corruption models
- Provenance pins (URL + commit/SHA-256) and scoped verdicts

## What this is not

- Not the proprietary MCE runtime, controller, or discovery stack
- Not a campaign against other organizations — claims are checked whether they confirm or contradict
- Not a substitute for full analytic proofs: finite-domain and exact-identity scopes are stated per benchmark

## Benchmarks (B001–B004)

| ID | Organization | Scoped claim | Verdict |
| --- | --- | --- | --- |
| B001 | OpenAI | Twisted Fox matrix Eq. (15) | `EXACT_IDENTITY_VERIFIED` |
| B002 | Google DeepMind | Kissing construction ⇒ \(K(11)\ge 593\) | `EXACT_IDENTITY_VERIFIED` |
| B003 | Google DeepMind | Rank-48 ⟨4,4,4⟩ tensor decomposition | `EXACT_IDENTITY_VERIFIED` |
| B004 | Anthropic | Lemma 3.2 finite domain + Lemma 5.6 constant | `FINITE_DOMAIN_PASS` |

Details: [`docs/SCOREBOARD.md`](docs/SCOREBOARD.md), [`docs/FINAL_REPORT.md`](docs/FINAL_REPORT.md), each `benchmarks/*/README.md`.

## Quick start

```bash
python -m pip install -e ".[dev]"
python tools/run_all.py --smoke          # CI-sized
python tools/run_all.py --full --animate # full reproductions + GIFs
python tools/validate_results.py
python tools/generate_report.py
```

CPU-first. No LLM inference required. No private AxioVect credentials.

## Policies

- [`docs/SCIENTIFIC_INTEGRITY.md`](docs/SCIENTIFIC_INTEGRITY.md)
- [`docs/IP_BOUNDARY.md`](docs/IP_BOUNDARY.md)
- [`docs/PROVENANCE.md`](docs/PROVENANCE.md)
- [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md)
- [`docs/STATUS.md`](docs/STATUS.md)

## License

Independently authored code and documentation in this repository are licensed under the **Apache License 2.0** — see [`LICENSE`](LICENSE).

Third-party manuscripts and datasets keep their upstream licenses and are **not** relicensed by this repository. Prefer pin+fetch with SHA-256; see [`third_party_notices/`](third_party_notices/).

## Citation

See [`CITATION.cff`](CITATION.cff). https://axiovect.com
