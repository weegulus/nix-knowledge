---
source: cairns/nixos-man-configuration-adding-custom-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-adding-custom-packages

> NixOS manual, configuration/adding-custom-packages.section.md: Adding Custom Packages -- It's possible that a package you need is not available in NixOS.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/adding-custom-packages.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-custom-packages

# Adding Custom Packages {#sec-custom-packages}

It's possible that a package you need is not available in NixOS. In that
case, you can do two things. Either you can package it with Nix, or you can try
to use prebuilt packages from upstream. Due to the peculiarities of NixOS, it
is important to note that building software from source is often easier than
using pre-built executables.

## Related cairns

- [[nix-reference]]
