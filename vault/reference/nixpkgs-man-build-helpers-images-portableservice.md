---
source: cairns/nixpkgs-man-build-helpers-images-portableservice.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-portableservice

> nixpkgs manual, build-helpers/images/portableservice.section.md: pkgs.portableService -- `pkgs.portableService` is a function to create Portable Services in a read-only, immutable, `squashfs` raw disk image.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/portableservice.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-portableService

# pkgs.portableService {#sec-pkgs-portableService}

`pkgs.portableService` is a function to create [Portable Services](https://systemd.io/PORTABLE_SERVICES/) in a read-only, immutable, `squashfs` raw disk image.
This lets you use Nix to build images which can be run on many recent Linux distributions.

::: {.note}
Portable services are supported starting with systemd 239 (released on 2018-06-22).
:::

The generated image will contain the file system structure as required by the Portable Services specification, along with the packages given to `portableService` and all of their dependencies.
When generated, the image will exist in the Nix store with the `.raw` file extension, as required by the specification.
See [](#ex-portableService-hello) to understand how to use the output of `portableService`.

## Related cairns

- [[nix-reference]]
