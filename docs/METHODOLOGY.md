# Methodology

## Architecture

Each benchmark directory contains:

- `README.md` — claim, scope, how to run
- `manifest.json` — machine metadata
- `sources.json` — pinned primary sources and checksums
- `fetch_inputs.py` — download + hash verification
- `verify.py` — independent reference verification
- `adversarial.py` — controlled corruptions / invalid controls
- `animate.py` — GIF generated from executed results (never fabricates verified values)
- `tests/` — automated correctness tests
- `results/` — JSON outputs

Shared tooling lives in `tools/`. Schema: `schemas/benchmark-result.schema.json`.

## Execution modes

- **Smoke:** deterministic bounded subset for CI.
- **Full:** complete reproduction as documented in each benchmark README.

Failed verification exits nonzero. Animation reads verified JSON; it must not invent passing results.

## Adversarial testing

For each benchmark we record:

- Valid controls (clean inputs still pass)
- Invalid controls / corruption model
- Generated / invalid / detected counts
- False positives / false negatives when identifiable
- Witnesses and selection method

Independent oracles (e.g. reconstructing a Fox matrix from a presentation, rebuilding a tensor from factors) are preferred over self-consistency of a single artifact.

## Animations

One computational GIF per successfully reproduced experiment. Frames are labeled as standalone reference verification with AxioVect branding (axiovect.com). Projections/schematics are labeled as such. Source code for animations is retained in `animate.py`.

## Scoreboard

The auto-generated scoreboard lists organization, scope, verdict, adversarial summary, reproduction instructions, sources, and `mce_runtime_eval: NOT_RUN` until a future authorized evaluation.
