---
source: cairns/nix-man-command-ref-nix-store-add-fixed-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-add-fixed-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/add-fixed.md: Description -- The operation `--add-fixed` adds the specified paths to the Nix store.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/add-fixed.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/add-fixed.html

## Description

The operation `--add-fixed` adds the specified paths to the Nix store.
Unlike `--add` paths are registered using the specified hashing
algorithm, resulting in the same output path as a fixed-output
derivation. This can be used for sources that are not available from a
public url or broke since the download expression was written.

This operation has the following options:

- `--recursive`

  Use recursive instead of flat hashing mode, used when adding
  directories to the store.

  *paths* that refer to symlinks are not dereferenced, but added to the store
  as symlinks with the same target.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
