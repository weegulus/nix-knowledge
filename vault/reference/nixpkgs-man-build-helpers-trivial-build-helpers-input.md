---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-input.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-input

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Input -- While the type signature(s) differ from [`runCommandWith`], individual arguments with the same name will have the same type and meaning: `name` (String) : Th...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommand-Input

### Input {#trivial-builder-runCommand-Input}

While the type signature(s) differ from [`runCommandWith`], individual arguments with the same name will have the same type and meaning:

`name` (String)
:   The derivation's name

`derivationArgs` (Attribute set *or* [function from `finalAttrs`](#trivial-builder-finalAttrs))
:   Additional parameters passed to [`mkDerivation`]

`buildCommand` (String *or* [function from `finalAttrs`](#trivial-builder-finalAttrs))
:   The command(s) run to build the derivation.


::: {.example #ex-runcommand-simple}

## Related cairns

- [[nix-reference]]
