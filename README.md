# MCE Benchmarks

**Open, independently reproducible mathematical verification and acceptance benchmarks** associated with [AxioVect](https://axiovect.com)’s Mathematical Cognition Engine (MCE).

> **Important:** Reference implementations in this repository are **not** the proprietary MCE runtime.  
> `mce_runtime_eval` is `NOT_RUN` until a future authorized evaluation.  
> Scientific integrity takes priority over marketing.

## What this is

AxioVect develops a proprietary Mathematical Cognition Engine. This public repository provides:

- reference computations against published mathematical claims,
- adversarial / consistency controls,
- machine-readable provenance and results,

so that MCE (and other systems) can eventually be evaluated against a transparent standard.

## What this is not

- Not a dump of proprietary MCE source, controllers, discovery pipelines, or private research.
- Not a campaign to discredit other organizations — claims are examined whether they confirm or contradict.
- Not a substitute for peer-reviewed analytic proofs: finite checks and exact identities are scoped accordingly.

## Benchmarks (B001–B004)

| ID | Organization | Claim (scoped) |
| --- | --- | --- |
| B001 | OpenAI | Twisted Fox matrix Eq. (15) for Wall’s D(2) preprint |
| B002 | Google DeepMind | Kissing construction ⇒ \(K(11)\ge 593\) |
| B003 | Google DeepMind | Rank-48 ⟨4,4,4⟩ tensor decomposition |
| B004 | Anthropic | Lemma 3.2 finite-domain tests + Lemma 5.6 constant |

See `docs/SCOREBOARD.md` (generated) and each `benchmarks/*/README.md`.

## Quick start

```bash
python -m pip install -e ".[dev]"
python tools/run_all.py --smoke          # CI-sized
python tools/run_all.py --full --animate # full reproductions + GIFs
python tools/validate_results.py
python tools/generate_report.py
```

CPU-first. No LLM inference required to execute benchmarks. No private AxioVect credentials.

## Policies

- [`docs/SCIENTIFIC_INTEGRITY.md`](docs/SCIENTIFIC_INTEGRITY.md)
- [`docs/IP_BOUNDARY.md`](docs/IP_BOUNDARY.md)
- [`docs/PROVENANCE.md`](docs/PROVENANCE.md)
- [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md)
- [`docs/STATUS.md`](docs/STATUS.md)

## License

Independently authored benchmark code: **Apache-2.0** (subject to owner approval of the public license choice).  
Third-party manuscripts/data retain their own licenses — see `third_party_notices/`.

## Citation

See `CITATION.cff`. Link: https://axiovect.com
