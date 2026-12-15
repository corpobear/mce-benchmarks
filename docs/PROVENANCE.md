# Provenance Standard

Every benchmark must record enough information for an independent party to re-obtain inputs and re-run checks.

## Required fields (per result JSON)

- Benchmark ID and version
- Claim under test (quoted or paraphrased with citation)
- Primary URL(s)
- Manuscript version / section / equation identifiers
- Upstream source commit SHA (when applicable)
- SHA-256 of fetched inputs
- Assumptions and domain of the check
- Arithmetic implementation (e.g. SymPy CyclotomicField, Python `int`)
- Dependencies and versions
- Environment summary (OS, Python, CPU model when measured)
- Wall time / peak RSS when measured
- Test counts; expected vs observed
- Witnesses for failures or adversarial detections
- Explicit limitations / out-of-scope claims
- Repository commit SHA that produced the result
- Verdict from the vocabulary in `SCIENTIFIC_INTEGRITY.md`

## Input acquisition

1. Prefer official primary sources (publisher PDF, pinned Git commit, arXiv version).
2. Record URL + content hash before parsing.
3. Transcribe mathematical objects independently when the claim depends on a formula; do not treat conversation-supplied matrices as primary.
4. If a source is inaccessible, mark the benchmark `INCONCLUSIVE` or blocked and continue others.

## Pinning used by B001–B004

See each benchmark’s `sources.json` for the authoritative pin list. Summary:

| ID | Primary sources |
| --- | --- |
| B001 | OpenAI Math preprint *A Counterexample to Wall’s D(2) Problem* (2026-10-06), Eq. (15) |
| B002 | arXiv:2506.13131 + AlphaEvolve notebook commit `4226acbf…`, Appendix B.11 |
| B003 | Same AlphaEvolve sources; rank-48 `<4,4,4>` decomposition |
| B004 | Anthropic/Claude manuscript PDF (reported 2026-08-11); Lemmas 3.2 & 5.6 |
