# Release readiness checklist (owner approval required)

Do **not** merge to default, publish a GitHub Release, or change visibility until the owner explicitly approves.

## Content

- [x] Scientific integrity / IP / provenance / methodology docs
- [x] B001–B004 independent verify + adversarial + tests
- [x] Machine-readable results + scoreboard generator
- [x] CI smoke workflow
- [x] Animations from executed results (4 GIFs)
- [x] IP/security audit written
- [ ] Owner review of draft PR
- [x] Original code licensed Apache-2.0 (`LICENSE`)
- [ ] Owner decision on Anthropic PDF redistribution / NOTICE text (fetch-only today)
- [ ] Merge to default (owner only)
- [ ] Optional tagged release notes (owner only)

## Proposed release notes (draft)

```text
mce-benchmarks 0.1.0-rc1 — Independent reference verifications (B001–B004)

- Open, CPU-first, no LLM required, no proprietary MCE
- B001 Wall D(2) Fox matrix Eq.(15): EXACT_IDENTITY_VERIFIED (20/20)
- B002 Kissing K(11)≥593: EXACT_IDENTITY_VERIFIED (175528 pairs; safety 31644395234955)
- B003 Rank-48 <4,4,4>: EXACT_IDENTITY_VERIFIED (4096/4096)
- B004 Riemann lemmas: FINITE_DOMAIN_PASS on new documented domain; R(ψ_MT) matched closed form
- mce_runtime_eval: NOT_RUN
```

## Commands before any release

```bash
python tools/run_all.py --full --animate
python tools/validate_results.py
python tools/generate_report.py
pytest -q
```
