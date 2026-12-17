---
source: cairns/nixos-man-configuration-user-mgmt-create-users-and-groups-with-systemd-sysusers.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-user-mgmt-create-users-and-groups-with-systemd-sysusers

> NixOS manual, configuration/user-mgmt.chapter.md: Create users and groups with `systemd-sysusers` -- ::: {.note} This is experimental.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/user-mgmt.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-systemd-sysusers

## Create users and groups with `systemd-sysusers` {#sec-systemd-sysusers}

::: {.note}
This is experimental.

Please consider using [Userborn](#sec-userborn) over systemd-sysusers as it's
more feature complete.
:::

Instead of using a custom perl script to create users and groups, you can use
systemd-sysusers:

```nix
{ systemd.sysusers.enable = true; }
```

The primary benefit of this is to remove a dependency on perl.

## Related cairns

- [[nix-reference]]
