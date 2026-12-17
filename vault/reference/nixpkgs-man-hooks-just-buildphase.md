---
source: cairns/nixpkgs-man-hooks-just-buildphase.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-just-buildphase

> nixpkgs manual, hooks/just.section.md: `buildPhase` -- This phase attempts to invoke `just` with the default recipe.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/just.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#just-hook-buildPhase

## `buildPhase` {#just-hook-buildPhase}

This phase attempts to invoke `just` with [the default recipe](https://just.systems/man/en/the-default-recipe.html).

[]{#just-hook-dontUseJustBuild} This behavior can be disabled by setting `dontUseJustBuild` to `true`.

## Related cairns

- [[nix-reference]]
