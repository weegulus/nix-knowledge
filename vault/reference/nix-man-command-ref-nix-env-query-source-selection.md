---
source: cairns/nix-man-command-ref-nix-env-query-source-selection.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-query-source-selection

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/query.md: Source selection -- The following flags specify the set of things on which the query operates.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/query.html

# Source selection

The following flags specify the set of things on which the query
operates.

  - `--installed`

    The query operates on the store paths that are installed in the
    current generation of the active profile. This is the default.

  - `--available` / `-a`

    The query operates on the derivations that are available in the
    active Nix expression.

## Related cairns

- [[nix-reference]]
