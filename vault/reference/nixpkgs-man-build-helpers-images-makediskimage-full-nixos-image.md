---
source: cairns/nixpkgs-man-build-helpers-images-makediskimage-full-nixos-image.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-makediskimage-full-nixos-image

> nixpkgs manual, build-helpers/images/makediskimage.section.md: Full NixOS image -- - arbitrary contents with permissions can be placed in the target filesystem using `contents` - a `/etc/nixpkgs/nixos/configuration.nix` can be provided thro...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/makediskimage.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-make-disk-image-features-full-image

### Full NixOS image {#sec-make-disk-image-features-full-image}

- arbitrary contents with permissions can be placed in the target filesystem using `contents`
- a `/etc/nixpkgs/nixos/configuration.nix` can be provided through `configFile`
- bootloaders are supported
- EFI variables can be mutated during image production and the result is exposed in `$out`
- boot partition size when partition table is `efi` or `hybrid`

## Related cairns

- [[nix-reference]]
