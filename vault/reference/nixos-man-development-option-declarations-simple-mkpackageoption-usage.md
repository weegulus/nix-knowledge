---
source: cairns/nixos-man-development-option-declarations-simple-mkpackageoption-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-simple-mkpackageoption-usage

> NixOS manual, development/option-declarations.section.md: Simple `mkPackageOption` usage --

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

## Related cairns

- [[nix-reference]]
