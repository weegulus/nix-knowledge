---
source: cairns/nixos-man-development-option-declarations-extensible-type-placeholder-in-the-service-module.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-extensible-type-placeholder-in-the-service-module

> NixOS manual, development/option-declarations.section.md: Extensible type placeholder in the service module --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### Extensible type placeholder in the service module
```nix
{
  services.xserver.displayManager.enable = mkOption {
    description = "Display manager to use";
    type = with types; nullOr (enum [ ]);
  };
}
```
:::

::: {#ex-option-declaration-eot-backend-gdm .example}

## Related cairns

- [[nix-reference]]
