---
source: cairns/nix-man-development-static-analysis-custom-clang-tidy-plugin.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-static-analysis-custom-clang-tidy-plugin

> nix 2.35.6+jobserver (live) manual, development/static-analysis.md: Custom clang-tidy plugin -- The Nix project includes infrastructure for custom clang-tidy checks in `src/clang-tidy-plugin/`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/static-analysis.md`
url: https://nix.dev/manual/nix/latest/development/static-analysis.html

## Custom clang-tidy plugin

The Nix project includes infrastructure for custom clang-tidy checks in `src/clang-tidy-plugin/`.
These checks can enforce Nix-specific coding patterns that aren't covered by standard clang-tidy checks.

To add a new custom check:

1. Add the check implementation in `src/clang-tidy-plugin/`
2. Register it in `nix-clang-tidy-checks.cc`
3. Enable it in `.clang-tidy` with the `nix-` prefix

## Related cairns

- [[nix-reference]]
