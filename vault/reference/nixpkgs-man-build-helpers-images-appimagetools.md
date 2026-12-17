---
source: cairns/nixpkgs-man-build-helpers-images-appimagetools.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-appimagetools

> nixpkgs manual, build-helpers/images/appimagetools.section.md: pkgs.appimageTools -- `pkgs.appimageTools` is a set of functions for extracting and wrapping AppImage files.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/appimagetools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-appimageTools

# pkgs.appimageTools {#sec-pkgs-appimageTools}

`pkgs.appimageTools` is a set of functions for extracting and wrapping [AppImage](https://appimage.org/) files.
They are meant to be used if traditional packaging from source is infeasible, or if it would take too long.
To quickly run an AppImage file, `pkgs.appimage-run` can be used as well.

::: {.warning}
The `appimageTools` API is unstable and may be subject to backwards-incompatible changes in the future.
:::

## Related cairns

- [[nix-reference]]
