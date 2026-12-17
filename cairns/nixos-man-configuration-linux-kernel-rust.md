+++
name = "nixos-man-configuration-linux-kernel-rust"
description = "NixOS manual, configuration/linux-kernel.chapter.md: Rust -- The Linux kernel does not have Rust language support enabled by default."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/linux-kernel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-linux-rust

## Rust {#sec-linux-rust}

The Linux kernel does not have Rust language support enabled by
default. For kernel versions 6.7 or newer, experimental Rust support
can be enabled. In a NixOS configuration, set:

```nix
{
  boot.kernelPatches = [
    {
      name = "Rust Support";
      patch = null;
      features = {
        rust = true;
      };
    }
  ];
}
```
