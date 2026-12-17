---
source: cairns/nixos-man-installation-building-nixos.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-nixos

> NixOS manual, installation/building-nixos.chapter.md: Building a NixOS (Live) ISO -- Default live installer configurations are available inside `nixos/modules/installer/cd-dvd`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-nixos.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-building-image

# Building a NixOS (Live) ISO {#sec-building-image}

Default live installer configurations are available inside `nixos/modules/installer/cd-dvd`.
For building other system images, see [Building Images with `nixos-rebuild build-image`](#sec-image-nixos-rebuild-build-image).

You have two options:

- Use any of those default configurations as is
- Combine them with (any of) your host config(s)

System images, such as the live installer ones, know how to enforce configuration settings
on which they immediately depend in order to work correctly.

However, if you are confident, you can opt to override those
enforced values with `mkForce`.

## Related cairns

- [[nix-reference]]
