---
source: cairns/nixpkgs-man-hooks-haredo-installphase.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-haredo-installphase

> nixpkgs manual, hooks/haredo.section.md: `installPhase` -- This phase attempts to build the `install.do` target, if it exists.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/haredo.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#haredo-hook-installPhase

## `installPhase` {#haredo-hook-installPhase}

This phase attempts to build the `install.do` target, if it exists.

[]{#haredo-hook-haredoInstallTargets} Targets can be explicitly set by adding a string to the `haredoInstallTargets` list.

[]{#haredo-hook-dontUseHaredoInstall} This behavior can be disabled by setting `dontUseHaredoInstall` to `true`.

## Related cairns

- [[nix-reference]]
