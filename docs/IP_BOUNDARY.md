# Intellectual Property Boundary

## Purpose

`mce-benchmarks` is a **public** repository. It must never expose AxioVect proprietary MCE technology.

## Must not appear in this repository (including git history)

- MCE runtime, cognitive controller, mechanism selection, or discovery pipelines
- Private research notes, adaptive reasoning internals, evidence ledger, epistemic logic
- GRE/ECE internals, private APIs, deployment infrastructure, secrets, credentials
- Source copied from private AxioVect repositories (`corpobear/Axiovect`, `corpobear/math`, `corpobear/GCE-2.0`, or equivalents)
- Private git submodules

## What this repository may contain

- Independently authored reference verifiers and adversarial generators
- Public primary-source citations and pinned downloads with checksums
- Machine-readable results from those public reference computations
- Documentation of methodology, provenance, limitations, and third-party licenses

## Third-party material

- Prefer pin + fetch + SHA-256 over vendoring large datasets.
- Redistribution of third-party research artifacts must respect their licenses.
- Do not assume downloadable research data may be redistributed under this repository’s license without checking.
- Document assessments under `third_party_notices/` and in release audit reports.

## Future MCE evaluation

Benchmark specs, independent reference verifiers, expected invariants, and adversarial generators are separated from any future system-under-test (SUT) adapter. **No private MCE adapter is implemented here.** Reference solutions must not be supplied to MCE for blind discovery tests within this repository.
