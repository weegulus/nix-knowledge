---
source: cairns/nixpkgs-man-hooks-haredo-buildphase.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-haredo-buildphase

> nixpkgs manual, hooks/haredo.section.md: `buildPhase` -- This phase attempts to build the default target.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/haredo.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#haredo-hook-buildPhase

## `buildPhase` {#haredo-hook-buildPhase}

This phase attempts to build the default target.

[]{#haredo-hook-haredoBuildTargets} Targets can be explicitly set by adding a string to the `haredoBuildTargets` list.

[]{#haredo-hook-dontUseHaredoBuild} This behavior can be disabled by setting `dontUseHaredoBuild` to `true`.

## Related cairns

- [[nix-reference]]
