---
source: cairns/nix-man-command-ref-nix-store-print-env-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-print-env-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/print-env.md: Description -- The operation `--print-env` prints out the environment of a derivation in a format that can be evaluated by a shell.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/print-env.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/print-env.html

## Description

The operation `--print-env` prints out the environment of a derivation
in a format that can be evaluated by a shell. The command line arguments
of the builder are placed in the variable `_args`.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
