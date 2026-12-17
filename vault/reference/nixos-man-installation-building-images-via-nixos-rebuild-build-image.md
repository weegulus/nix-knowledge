---
source: cairns/nixos-man-installation-building-images-via-nixos-rebuild-build-image.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-images-via-nixos-rebuild-build-image

> NixOS manual, installation/building-images-via-nixos-rebuild-build-image.chapter.md: Building Images with `nixos-rebuild build-image` -- Nixpkgs contains a variety of modules to build custom images for different virtualization platforms and cloud providers, such as e.g.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-images-via-nixos-rebuild-build-image.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-image-nixos-rebuild-build-image

# Building Images with `nixos-rebuild build-image` {#sec-image-nixos-rebuild-build-image}

Nixpkgs contains a variety of modules to build custom images for different virtualization platforms and cloud providers, such as e.g. `amazon-image.nix` and `proxmox-lxc.nix`.

While those can be imported directly, `system.build.images` provides an attribute set mapping variant names to image derivations. Available variants are defined - end extendable - in `image.modules`, an attribute set mapping variant names to NixOS modules.

All of those images can be built via both, their `system.build.image` attribute and the `nixos-rebuild build-image` command.

For example, to build an Amazon image from your existing NixOS configuration, run:

```ShellSession
$ nixos-rebuild build-image --image-variant amazon
[...]
Done. The disk image can be found in /nix/store/[hash]-nixos-image-amazon-25.05pre-git-x86_64-linux/nixos-image-amazon-25.05pre-git-x86_64-linux.vpc
```

To get a list of all variants available, run `nixos-rebuild build-image` without arguments.

::: {.example #ex-nixos-rebuild-build-image-customize}

## Related cairns

- [[nix-reference]]
