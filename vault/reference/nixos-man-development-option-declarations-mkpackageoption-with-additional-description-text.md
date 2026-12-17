---
source: cairns/nixos-man-development-option-declarations-mkpackageoption-with-additional-description-text.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-mkpackageoption-with-additional-description-text

> NixOS manual, development/option-declarations.section.md: `mkPackageOption` with additional description text --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### `mkPackageOption` with additional description text
```nix
mkPackageOption pkgs [ "python312Packages" "torch" ]
  {
    extraDescription = "This is an example and doesn't actually do anything.";
  }
  # is like
  lib.mkOption
  {
    type = lib.types.package;
    default = pkgs.python312Packages.torch;
    defaultText = lib.literalExpression "pkgs.python312Packages.torch";
    description = "The pytorch package to use. This is an example and doesn't actually do anything.";
  }
```
:::

## Related cairns

- [[nix-reference]]
