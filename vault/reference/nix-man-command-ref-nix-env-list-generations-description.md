---
source: cairns/nix-man-command-ref-nix-env-list-generations-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-list-generations-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/list-generations.md: Description -- This operation print a list of all the currently existing generations for the active profile.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/list-generations.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/list-generations.html

# Description

This operation print a list of all the currently existing generations
for the active profile. These may be switched to using the
`--switch-generation` operation. It also prints the creation date of the
generation, and indicates the current generation.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
