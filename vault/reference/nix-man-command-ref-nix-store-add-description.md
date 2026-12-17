---
source: cairns/nix-man-command-ref-nix-store-add-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-add-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/add.md: Description -- The operation `--add` adds the specified paths to the Nix store.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/add.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/add.html

# Description

The operation `--add` adds the specified paths to the Nix store. It
prints the resulting paths in the Nix store on standard output.

*paths* that refer to symlinks are not dereferenced, but added to the store
as symlinks with the same target.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
