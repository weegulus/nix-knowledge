---
source: cairns/nixpkgs-man-stdenv-stdenv-purity-in-nixpkgs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-purity-in-nixpkgs

> nixpkgs manual, stdenv/stdenv.chapter.md: Purity in Nixpkgs -- *Measures taken to prevent dependencies on packages outside the store, and what you can do to prevent them.* GCC doesn’t search in locations such as `/usr/in...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-purity-in-nixpkgs

## Purity in Nixpkgs {#sec-purity-in-nixpkgs}

*Measures taken to prevent dependencies on packages outside the store, and what you can do to prevent them.*

GCC doesn’t search in locations such as `/usr/include`. In fact, attempts to add such directories through the `-I` flag are filtered out. Likewise, the linker (from GNU binutils) doesn’t search in standard locations such as `/usr/lib`. Programs built on Linux are linked against a GNU C Library that likewise doesn’t search in the default system locations.

## Related cairns

- [[nix-reference]]
