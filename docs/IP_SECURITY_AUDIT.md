# IP / Security Audit — mce-benchmarks

Date: 2026-12-15 (Europe/Bratislava)  
Branch: `cursor/research-b001-b004-reproducibility-935a`  
Auditor: autonomous research agent (independent reference code only)

## Scope

Full public tree of `corpobear/mce-benchmarks` on this branch, including scripts, docs, results JSON, and GIFs.

## Findings

| Check | Result |
| --- | --- |
| Proprietary MCE runtime / controller / discovery code | **Not present** |
| Private AxioVect repo content / submodules | **None** (no `.gitmodules`) |
| Secrets, credentials, private API endpoints | **Not present** |
| References to MCE | Policy/denial language only (`NOT_RUN`, “not proprietary MCE”) |
| Third-party PDFs/notebooks in git | **Not committed** (fetch+SHA-256; caches gitignored) |
| License choice for original code | Apache-2.0 proposed (owner approval) |
| Anthropic PDF redistribution | **Fetch-only**; do not relicense under Apache-2.0 without clearance (`third_party_notices/`) |
| OpenAI math / AlphaEvolve materials | Apache-2.0 upstream; pin+fetch preferred |

## Residual risks

1. Future contributors might paste proprietary notes — keep PR review checklist item.
2. Anthropic manuscript host license is not clearly OSI on the asset URL — keep out of redistributed release tarballs unless cleared.
3. Result GIFs are generated from executed runs; regenerate after code changes (do not hand-edit frames to invent verdicts).

## Verdict

**PASS for draft PR / founder review.** Suitable as a public scientific repository provided the above redistribution caveats remain documented. No merge/release/visibility change in this audit.
