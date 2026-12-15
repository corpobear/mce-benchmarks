# Status — mce-benchmarks

Last updated: 2026-12-15 16:00 Europe/Bratislava

## Branch

- Working branch: `cursor/research-b001-b004-reproducibility-935a`
- Draft PR for founder review (do **not** merge without approval)
- No release / visibility change without owner approval

## Phase checklist

| Phase | State |
| --- | --- |
| Repo init + scientific/IP policies | done |
| Primary-source acquisition + provenance | done |
| Independent B001–B004 implementation | done |
| Adversarial + oracle validation | done |
| Animations | done (4 GIFs) |
| Automated reporting + CI | done |
| IP/licensing/security audit | done |
| Release candidate / draft PR | ready for founder review |

## Benchmark status

| ID | Verify | Adversarial | Animation | Notes |
| --- | --- | --- | --- | --- |
| B001 Wall D(2) | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS 20/20 | yes | Fox Eq.(15) 20/20 |
| B002 Kissing K(11)≥593 | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS 11/11 sign-flip | yes | safety 31644395234955; +1 negative control |
| B003 Rank-48 ⟨4,4,4⟩ | EXACT_IDENTITY_VERIFIED | FINITE_DOMAIN_PASS 2304+48 | yes | removal histogram ≠ brief target (reported actual) |
| B004 Riemann zeta | FINITE_DOMAIN_PASS | FINITE_DOMAIN_PASS | yes | new domain 1290 pairs; R(ψ_MT) exact match |

## Blockers

Awaiting owner review/approval to merge or release. Anthropic PDF redistribution policy needs owner call.

## How to resume

1. Review draft PR + `docs/FINAL_REPORT.md`
2. `python tools/run_all.py --full --animate` to regenerate
3. Do not merge/release without explicit owner approval
