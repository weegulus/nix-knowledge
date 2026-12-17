---
source: cairns/nixpkgs-man-hooks-haredo-checkphase.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-haredo-checkphase

> nixpkgs manual, hooks/haredo.section.md: `checkPhase` -- This phase searches for the `check.do` or `test.do` targets, running them if they exist.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/haredo.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#haredo-hook-checkPhase

## `checkPhase` {#haredo-hook-checkPhase}

This phase searches for the `check.do` or `test.do` targets, running them if they exist.

[]{#haredo-hook-haredoCheckTargets} Targets can be explicitly set by adding a string to the `haredoCheckTargets` list.

[]{#haredo-hook-dontUseHaredoCheck} This behavior can be disabled by setting `dontUseHaredoCheck` to `true`.

## Related cairns

- [[nix-reference]]
