---
source: cairns/nix-man-development-static-analysis-ci-integration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-static-analysis-ci-integration

> nix 2.35.6+jobserver (live) manual, development/static-analysis.md: CI integration -- clang-tidy runs automatically on every pull request via GitHub Actions.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/static-analysis.md`
url: https://nix.dev/manual/nix/latest/development/static-analysis.html

## CI integration

clang-tidy runs automatically on every pull request via GitHub Actions.
The CI job builds `.#hydraJobs.clangTidy.x86_64-linux` which:

1. Builds all components with debug mode (for faster compilation)
2. Runs clang-tidy on each component
3. Fails if any warnings are found (warnings are treated as errors)

## Related cairns

- [[nix-reference]]
