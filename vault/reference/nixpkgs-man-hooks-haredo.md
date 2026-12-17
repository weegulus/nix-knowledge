---
source: cairns/nixpkgs-man-hooks-haredo.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-haredo

> nixpkgs manual, hooks/haredo.section.md: `haredo` -- This hook uses the `haredo` command runner to build, check, and install the package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/haredo.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#haredo-hook

# `haredo` {#haredo-hook}

This hook uses [the `haredo` command runner](https://sr.ht/~autumnull/haredo/) to build, check, and install the package. It overrides `buildPhase`, `checkPhase`, and `installPhase` by default.

The hook builds its targets in parallel if [`enableParallelBuilding`](#var-stdenv-enableParallelBuilding) is set to `true`.

## Related cairns

- [[nix-reference]]
