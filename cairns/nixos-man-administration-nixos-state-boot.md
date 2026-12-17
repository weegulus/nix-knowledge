+++
name = "nixos-man-administration-nixos-state-boot"
description = "NixOS manual, administration/nixos-state.section.md: `/boot` -- `/boot` should also be persistent, as it contains: - the kernel and initrd which the bootloader loads, - the bootloader's configuration, including the kernel..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/nixos-state.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-state-boot

## `/boot` {#sec-state-boot}

`/boot` should also be persistent, as it contains:
- the kernel and initrd which the bootloader loads,
- the bootloader's configuration, including the kernel's command-line which
  determines the store path to use as system environment.
