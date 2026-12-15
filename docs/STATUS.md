# Status — mce-benchmarks

Last updated: 2026-12-15 16:00 Europe/Bratislava

## Branch

- Working branch: `cursor/research-b001-b004-reproducibility-935a`
- Do **not** merge to `master`, publish a release, or change visibility without owner approval

## Phase checklist

| Phase | State |
| --- | --- |
| Repo init + scientific/IP policies | done |
| Primary-source acquisition + provenance | done (pins in sources.json) |
| Independent B001–B004 implementation | in progress (running) |
| Adversarial + oracle validation | in progress |
| Animations | pending |
| Automated reporting + CI | scaffolded |
| IP/licensing/security audit | pending |
| Release candidate / draft PR | pending |

## Benchmark status

| ID | Verify | Adversarial | Animation | Notes |
| --- | --- | --- | --- | --- |
| B001 Wall D(2) | code ready | code ready | code ready | Eq. (15) independent Fox reconstruction |
| B002 Kissing K(11)≥593 | code ready | code ready | code ready | Pinned AlphaEvolve notebook |
| B003 Rank-48 ⟨4,4,4⟩ | code ready | code ready | code ready | Scaled Gaussian integers |
| B004 Riemann zeta | code ready | code ready | code ready | New documented Hermitian domain |

## Blockers

- B004: prior 569025-pair domain not reconstructible → new domain `H_real_symmetric_small_v1` documented; counts will differ from brief targets by design.

## How to resume

1. `python tools/run_all.py --full --animate`
2. `python tools/validate_results.py && python tools/generate_report.py`
3. Update this file with actual verdicts after the run.
