---
source: cairns/nixpkgs-man-build-helpers-fetchers-fetchhg.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-fetchhg

> nixpkgs manual, build-helpers/fetchers.chapter.md: `fetchhg` -- Used with Mercurial.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fetchhg

## `fetchhg` {#fetchhg}

Used with Mercurial. Expects `url`, `rev`, `hash`, overridable with [`<pkg>.overrideAttrs`](#sec-pkg-overrideAttrs).

A number of fetcher functions wrap lower-level fetchers such as `fetchurl`, `fetchzip`, and `fetchgit`. They are mainly convenience functions intended for commonly used destinations of source code in Nixpkgs. These wrapper fetchers are listed below.

## Related cairns

- [[nix-reference]]
