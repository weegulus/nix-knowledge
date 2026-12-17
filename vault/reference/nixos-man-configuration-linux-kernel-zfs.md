---
source: cairns/nixos-man-configuration-linux-kernel-zfs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-linux-kernel-zfs

> NixOS manual, configuration/linux-kernel.chapter.md: ZFS -- It's a common issue that the latest stable version of ZFS doesn't support the latest available Linux kernel.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/linux-kernel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-linux-zfs

## ZFS {#sec-linux-zfs}

It's a common issue that the latest stable version of ZFS doesn't support the latest
available Linux kernel. It is recommended to use the latest available LTS that's compatible
with ZFS. Usually this is the default kernel provided by nixpkgs (i.e. `pkgs.linuxPackages`).

## Related cairns

- [[nix-reference]]
