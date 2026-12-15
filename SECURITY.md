# Security Policy

## Scope

This repository contains public reference mathematics and scripts. It must not contain secrets, private credentials, private submodules, or proprietary MCE code.

## Reporting

If you discover accidental inclusion of secrets or proprietary material:

1. Do **not** open a public issue with the secret contents.
2. Contact the repository owner (`corpobear`) privately.
3. Rotate any exposed credentials immediately.

## Supply chain

- Prefer pinned URLs and SHA-256 verification for downloaded inputs.
- CI should fail on verification errors (nonzero exit).
- Do not add network calls that require private AxioVect authentication.
