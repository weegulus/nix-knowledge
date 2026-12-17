---
source: cairns/nixos-man-development-option-declarations-extending-services-xserver-displaymanager-enable-i-bd96a7.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-extending-services-xserver-displaymanager-enable-i-bd96a7

> NixOS manual, development/option-declarations.section.md: Extending `services.xserver.displayManager.enable` in the `gdm` module --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### Extending `services.xserver.displayManager.enable` in the `gdm` module
```nix
{
  services.xserver.displayManager.enable = mkOption { type = with types; nullOr (enum [ "gdm" ]); };
}
```
:::

::: {#ex-option-declaration-eot-backend-sddm .example}

## Related cairns

- [[nix-reference]]
