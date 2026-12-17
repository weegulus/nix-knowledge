---
source: cairns/nix-man-command-ref-nix-env-switch-profile-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-switch-profile-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/switch-profile.md: Description -- This operation makes *path* the current profile for the user.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/switch-profile.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/switch-profile.html

# Description

This operation makes *path* the current profile for the user. That is,
the symlink `~/.nix-profile` is made to point to *path*.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
