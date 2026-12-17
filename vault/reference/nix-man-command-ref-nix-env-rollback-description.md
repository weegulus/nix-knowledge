---
source: cairns/nix-man-command-ref-nix-env-rollback-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-rollback-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/rollback.md: Description -- This operation switches to the “previous” generation of the active profile, that is, the highest numbered generation lower than the current generation, if it...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/rollback.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/rollback.html

# Description

This operation switches to the “previous” generation of the active
profile, that is, the highest numbered generation lower than the current
generation, if it exists. It is just a convenience wrapper around
`--list-generations` and `--switch-generation`.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
