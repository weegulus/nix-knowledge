---
source: cairns/nixos-man-installation-building-images-via-nixos-rebuild-build-image-customize-specific-image-variants.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-images-via-nixos-rebuild-build-image-customize-specific-image-variants

> NixOS manual, installation/building-images-via-nixos-rebuild-build-image.chapter.md: Customize specific image variants -- The `image.modules` option can be used to set specific options per image variant, in a similar fashion as specialisations for generic NixOS configurations.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-images-via-nixos-rebuild-build-image.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-image-nixos-rebuild-build-image-customize

## Customize specific image variants {#sec-image-nixos-rebuild-build-image-customize}

The `image.modules` option can be used to set specific options per image variant, in a similar fashion as [specialisations](options.html#opt-specialisation) for generic NixOS configurations.

E.g. images for the cloud provider Linode use `grub2` as a bootloader by default. If you are using `systemd-boot` on other platforms and want to disable it for Linode only, you could use the following options:

``` nix
{
  image.modules.linode = {
    boot.loader.systemd-boot.enable = lib.mkForce false;
  };
}
```

## Related cairns

- [[nix-reference]]
