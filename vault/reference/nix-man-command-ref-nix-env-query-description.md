---
source: cairns/nix-man-command-ref-nix-env-query-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-query-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/query.md: Description -- The query operation displays information about either the store paths that are installed in the current generation of the active profile (`--installed`), or...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/query.html

# Description

The query operation displays information about either the store paths
that are installed in the current generation of the active profile
(`--installed`), or the derivations that are available for installation
in the active Nix expression (`--available`). It only prints information
about derivations whose symbolic name matches one of *names*.

The derivations are sorted by their `name` attributes.

## Related cairns

- [[nix-reference]]
