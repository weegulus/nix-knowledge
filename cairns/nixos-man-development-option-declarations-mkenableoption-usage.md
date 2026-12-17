+++
name = "nixos-man-development-option-declarations-mkenableoption-usage"
description = "NixOS manual, development/option-declarations.section.md: `mkEnableOption` usage --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### `mkEnableOption` usage
```nix
lib.mkEnableOption "magic"
  # is like
  lib.mkOption
  {
    type = lib.types.bool;
    default = false;
    example = true;
    description = "Whether to enable magic.";
  }
```
:::
