---
source: cairns/nixpkgs-man-hooks-just-checkphase.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-just-checkphase

> nixpkgs manual, hooks/just.section.md: `checkPhase` -- This phase attempts to invoke the `just test` recipe, if it is available.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/just.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#just-hook-checkPhase

## `checkPhase` {#just-hook-checkPhase}

This phase attempts to invoke the `just test` recipe, if it is available. This can be overridden by setting `checkTarget` to a string.

[]{#just-hook-dontUseJustCheck} This behavior can be disabled by setting `dontUseJustCheck` to `true`.

## Related cairns

- [[nix-reference]]
