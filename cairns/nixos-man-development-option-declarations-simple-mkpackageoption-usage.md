+++
name = "nixos-man-development-option-declarations-simple-mkpackageoption-usage"
description = "NixOS manual, development/option-declarations.section.md: Simple `mkPackageOption` usage --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### Simple `mkPackageOption` usage
```nix
lib.mkPackageOption pkgs "hello" { }
  # is like
  lib.mkOption
  {
    type = lib.types.package;
    default = pkgs.hello;
    defaultText = lib.literalExpression "pkgs.hello";
    description = "The hello package to use.";
  }
```
:::

::: {#ex-options-declarations-util-mkPackageOption-ghc .example}
