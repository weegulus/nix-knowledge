---
source: cairns/nix-man-command-ref-nix-store-verify-path-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-verify-path-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/verify-path.md: Description -- The operation `--verify-path` compares the contents of the given store paths to their cryptographic hashes stored in Nix’s database.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/verify-path.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/verify-path.html

## Description

The operation `--verify-path` compares the contents of the given store
paths to their cryptographic hashes stored in Nix’s database. For every
changed path, it prints a warning message. The exit status is 0 if no
path has changed, and 1 otherwise.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
