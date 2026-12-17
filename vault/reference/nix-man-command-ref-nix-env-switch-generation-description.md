---
source: cairns/nix-man-command-ref-nix-env-switch-generation-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-switch-generation-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/switch-generation.md: Description -- This operation makes generation number *generation* the current generation of the active profile.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/switch-generation.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/switch-generation.html

# Description

This operation makes generation number *generation* the current
generation of the active profile. That is, if the `profile` is the path
to the active profile, then the symlink `profile` is made to point to
`profile-generation-link`, which is in turn a symlink to the actual user
environment in the Nix store.

Switching will fail if the specified generation does not exist.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ./env-common.md}}

{{#include ../env-common.md}}

## Related cairns

- [[nix-reference]]
