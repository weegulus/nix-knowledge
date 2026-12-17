---
source: cairns/nix-man-command-ref-nix-env-uninstall-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-uninstall-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/uninstall.md: Description -- The uninstall operation creates a new user environment, based on the current generation of the active profile, from which the store paths designated by the s...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/uninstall.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/uninstall.html

# Description

The uninstall operation creates a new user environment, based on the
current generation of the active profile, from which the store paths
designated by the symbolic names *drvnames* are removed.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
