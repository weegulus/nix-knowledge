---
source: cairns/nixpkgs-man-languages-frameworks-hare-cross-compilation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-hare-cross-compilation

> nixpkgs manual, languages-frameworks/hare.section.md: Cross Compilation -- `hareHook` should handle cross compilation out of the box.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/hare.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#hareHook-cross-compilation

## Cross Compilation {#hareHook-cross-compilation}

`hareHook` should handle cross compilation out of the box. This is the main
purpose of `NIX_HAREFLAGS`: In it, the `-a` flag is passed with the architecture
of the `hostPlatform`.

However, manual intervention may be needed when a binary compiled by the build
process must be run for the build to complete --- *e. g.*, when using Hare's
`hare` module for code generation.

In those cases, `hareHook` provides the `hare-native` script, which is a wrapper
around the hare binary for using the native (`buildPlatform`) toolchain.

## Related cairns

- [[nix-reference]]
