---
source: cairns/nixpkgs-man-packages-build-support-pkgs-replacevars.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-build-support-pkgs-replacevars

> nixpkgs manual, packages/build-support.md: `pkgs.replaceVars` -- `pkgs.replaceVars <src> <replacements>` replaces all instances of `@varName@` (`@`s included) in file `src` with the respective value in the attribute set `r...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/build-support.md`
url: https://nixos.org/manual/nixpkgs/unstable/#pkgs-replacevars

## `pkgs.replaceVars` {#pkgs-replacevars}

`pkgs.replaceVars <src> <replacements>` replaces all instances of `@varName@` (`@`s included) in file `src` with the respective value in the attribute set `replacements`.

:::{.example #ex-pkgs-replace-vars}

## Related cairns

- [[nix-reference]]
