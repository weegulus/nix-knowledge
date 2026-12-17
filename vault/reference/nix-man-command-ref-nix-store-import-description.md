---
source: cairns/nix-man-command-ref-nix-store-import-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-import-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/import.md: Description -- The operation `--import` reads a serialisation of a set of store objects produced by `nix-store --export` from standard input, and adds those store objects t...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/import.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/import.html

# Description

The operation `--import` reads a serialisation of a set of [store objects](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-object) produced by [`nix-store --export`](./export.md) from standard input, and adds those store objects to the specified [Nix store](https://nix.dev/manual/nix/latest/store/index.html).
Paths that already exist in the target Nix store are ignored.
If a path [refers](https://nix.dev/manual/nix/latest/glossary.html#gloss-reference) to another path that doesn’t exist in the target Nix store, the import fails.

> **Note**
>
> For efficient transfer of closures to remote machines over SSH, use [`nix-copy-closure`](https://nix.dev/manual/nix/latest/command-ref/nix-copy-closure.html).

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
