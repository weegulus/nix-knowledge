---
source: cairns/nixos-man-administration-cleaning-store-nixos-boot-entries.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-cleaning-store-nixos-boot-entries

> NixOS manual, administration/cleaning-store.chapter.md: NixOS Boot Entries -- If your `/boot` partition runs out of space, after clearing old profiles you must rebuild your system with `nixos-rebuild boot` or `nixos-rebuild switch` to...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/cleaning-store.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sect-nixos-gc-boot-entries

## NixOS Boot Entries {#sect-nixos-gc-boot-entries}

If your `/boot` partition runs out of space, after clearing old profiles
you must rebuild your system with `nixos-rebuild boot` or `nixos-rebuild
switch` to update the `/boot` partition and clear space.

## Related cairns

- [[nix-reference]]
