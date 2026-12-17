---
source: cairns/nixpkgs-man-build-helpers-fixed-point-arguments-define-a-build-helper-with-lib-extendmkderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fixed-point-arguments-define-a-build-helper-with-lib-extendmkderivation

> nixpkgs manual, build-helpers/fixed-point-arguments.chapter.md: Define a build helper with `lib.extendMkDerivation` -- Use `lib.customisation.extendMkDerivation` to define a build helper with fixed-point support from an existing one.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fixed-point-arguments.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-build-helper-extendMkDerivation

## Define a build helper with `lib.extendMkDerivation` {#sec-build-helper-extendMkDerivation}

Use [`lib.customisation.extendMkDerivation`](#function-library-lib.customisation.extendMkDerivation) to define a build helper with fixed-point support from an existing one.
Its argument `extendDrvArgs` takes an attribute overlay similar to [`<pkg>.overrideAttrs`](#sec-pkg-overrideAttrs).

Besides overriding, `lib.extendMkDerivation` also supports `excludeDrvArgNames` to optionally exclude some arguments in the input fixed-point arguments from passing down to the base build helper (specified as `constructDrv`).

:::{.example #ex-build-helpers-extendMkDerivation}

## Related cairns

- [[nix-reference]]
