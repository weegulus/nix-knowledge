---
source: cairns/nix-man-command-ref-nix-store-query-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-query-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/query.md: Description -- The operation `--query` displays various bits of information about the store paths .

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/query.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/query.html

# Description

The operation `--query` displays various bits of information about the
store paths . The queries are described below. At most one query can be
specified. The default query is `--outputs`.

The paths *paths* may also be symlinks from outside of the Nix store, to
the Nix store. In that case, the query is applied to the target of the
symlink.

## Related cairns

- [[nix-reference]]
