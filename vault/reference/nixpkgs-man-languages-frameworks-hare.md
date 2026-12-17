---
source: cairns/nixpkgs-man-languages-frameworks-hare.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-hare

> nixpkgs manual, languages-frameworks/hare.section.md: Building Hare programs with `hareHook` -- The `hareHook` package sets up the environment for building Hare programs by doing the following: 1.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/hare.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-language-hare

## Building Hare programs with `hareHook` {#ssec-language-hare}

The `hareHook` package sets up the environment for building Hare programs by
doing the following:

1. Setting the `HARECACHE`, `HAREPATH` and `NIX_HAREFLAGS` environment variables;
1. Propagating `harec`, `qbe` and two wrapper scripts  for the hare binary.

It is not a function as is the case for some other languages --- *e. g.*, Go or
Rust ---, but a package to be added to `nativeBuildInputs`.

## Related cairns

- [[nix-reference]]
