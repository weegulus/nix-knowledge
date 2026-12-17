---
source: cairns/nix-man-command-ref-nix-store-export-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-export-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/export.md: Description -- The operation `--export` writes a serialisation of the given store objects to standard output in a format that can be imported into another Nix store with `n...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/export.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/export.html

## Description

The operation `--export` writes a serialisation of the given [store objects](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-object) to standard output in a format that can be imported into another [Nix store](https://nix.dev/manual/nix/latest/store/index.html) with [`nix-store --import`](./import.md).

> **Warning**
>
> This command *does not* produce a [closure](https://nix.dev/manual/nix/latest/glossary.html#gloss-closure) of the specified store paths.
> Trying to import a store object that refers to store paths not available in the target Nix store will fail.
>
> Use [`nix-store --query`](https://nix.dev/manual/nix/latest/command-ref/nix-store/query.html) to obtain the closure of a store path.

This command is different from [`nix-store --dump`](./dump.md), which produces a [Nix archive](https://nix.dev/manual/nix/latest/glossary.html#gloss-nar) that *does not* contain the set of [references](https://nix.dev/manual/nix/latest/glossary.html#gloss-reference) of a given store path.

> **Note**
>
> For efficient transfer of closures to remote machines over SSH, use [`nix-copy-closure`](https://nix.dev/manual/nix/latest/command-ref/nix-copy-closure.html).

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
