---
source: cairns/nixpkgs-man-build-helpers-special-mkshell-attributes.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkshell-attributes

> nixpkgs manual, build-helpers/special/mkshell.section.md: Attributes -- * `name` (default: `nix-shell`).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkshell.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkShell-attributes

## Attributes {#sec-pkgs-mkShell-attributes}

* `name` (default: `nix-shell`). Set the name of the derivation.
* `packages` (default: `[]`). Add executable packages to the `nix-shell` environment.
* `inputsFrom` (default: `[]`). Add build dependencies of the listed derivations to the `nix-shell` environment.
* `shellHook` (default: `""`). Bash statements that are executed by `nix-shell`.

... all the attributes of `stdenv.mkDerivation`.

## Related cairns

- [[nix-reference]]
