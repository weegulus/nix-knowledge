---
source: cairns/nixos-man-development-option-declarations-mkpackageoption-with-explicit-default-and-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-mkpackageoption-with-explicit-default-and-example

> NixOS manual, development/option-declarations.section.md: `mkPackageOption` with explicit default and example --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### `mkPackageOption` with explicit default and example
```nix
lib.mkPackageOption pkgs "GHC"
  {
    default = [ "ghc" ];
    example = "pkgs.haskellPackages.ghc.withPackages (hkgs: [ hkgs.primes ])";
  }
  # is like
  lib.mkOption
  {
    type = lib.types.package;
    default = pkgs.ghc;
    defaultText = lib.literalExpression "pkgs.ghc";
    example = lib.literalExpression "pkgs.haskellPackages.ghc.withPackages (hkgs: [ hkgs.primes ])";
    description = "The GHC package to use.";
  }
```
:::

::: {#ex-options-declarations-util-mkPackageOption-extraDescription .example}

## Related cairns

- [[nix-reference]]
