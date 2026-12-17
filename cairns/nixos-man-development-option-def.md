+++
name = "nixos-man-development-option-def"
description = "NixOS manual, development/option-def.section.md: Option Definitions -- Option definitions are generally straight-forward bindings of values to option names, like"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-def.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-option-definitions

# Option Definitions {#sec-option-definitions}

Option definitions are generally straight-forward bindings of values to
option names, like

```nix
{
  config = {
    services.httpd.enable = true;
  };
}
```

However, sometimes you need to wrap an option definition or set of
option definitions in a *property* to achieve certain effects:
