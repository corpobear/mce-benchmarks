# Agent notes for mce-benchmarks

## Mission

Public, independently reproducible mathematical verification / acceptance benchmarks related to AxioVect MCE evaluation. **Never expose proprietary MCE.**

## Rules of engagement

- Read `docs/SCIENTIFIC_INTEGRITY.md` and `docs/IP_BOUNDARY.md` before changing experiments.
- Work on a dedicated feature branch. Do not merge to default, publish a release, or change visibility without owner approval.
- Keep `docs/STATUS.md` current so another agent can resume without chat history.
- Never fabricate results. Never reuse proprietary conflict detectors or private AxioVect code.
- Do not modify `corpobear/Axiovect`, `corpobear/math`, or `corpobear/GCE-2.0`.

## Commands

```bash
python tools/run_all.py --smoke
python tools/run_all.py --full
python tools/validate_results.py
python tools/generate_report.py
```

Per benchmark: `python benchmarks/<id>/fetch_inputs.py` then `verify.py`, `adversarial.py`, `animate.py`.
