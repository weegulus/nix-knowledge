---
source: cairns/nixos-man-configuration-linux-kernel-building-a-custom-kernel.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-linux-kernel-building-a-custom-kernel

> NixOS manual, configuration/linux-kernel.chapter.md: Building a custom kernel -- Please refer to the Nixpkgs manual for the various ways of building a custom kernel.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/linux-kernel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-linux-config-customizing

## Building a custom kernel {#sec-linux-config-customizing}

Please refer to the Nixpkgs manual for the various ways of [building a custom kernel](https://nixos.org/nixpkgs/manual#sec-linux-kernel).

To use your custom kernel package in your NixOS configuration, set

```nix
{ boot.kernelPackages = pkgs.linuxPackagesFor yourCustomKernel; }
```

## Related cairns

- [[nix-reference]]
