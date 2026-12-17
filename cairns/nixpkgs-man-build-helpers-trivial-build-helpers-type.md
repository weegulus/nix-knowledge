+++
name = "nixpkgs-man-build-helpers-trivial-build-helpers-type"
description = "nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Type --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-runCommandWith-Type

### Type {#trivial-builder-runCommandWith-Type}

```
runCommandWith :: {
  name :: name;
  stdenv? :: Derivation;
  runLocal? :: Bool;
  derivationArgs? :: { ... } | finalAttrs@{ finalPackage :: Derivation, ... } -> { ... };
}
  -> (String | finalAttrs@{ finalPackage :: Derivation, ... } -> String)
  -> Derivation
```
