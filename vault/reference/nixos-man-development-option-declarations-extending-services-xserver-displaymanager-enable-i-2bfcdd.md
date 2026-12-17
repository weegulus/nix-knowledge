---
source: cairns/nixos-man-development-option-declarations-extending-services-xserver-displaymanager-enable-i-2bfcdd.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-extending-services-xserver-displaymanager-enable-i-2bfcdd

> NixOS manual, development/option-declarations.section.md: Extending `services.xserver.displayManager.enable` in the `sddm` module --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`

### Extending `services.xserver.displayManager.enable` in the `sddm` module
```nix
{
  services.xserver.displayManager.enable = mkOption { type = with types; nullOr (enum [ "sddm" ]); };
}
```
:::

The placeholder declaration is a standard `mkOption` declaration, but it
is important that extensible option declarations only use the `type`
argument.

Extensible option types work with any of the composed variants of `enum`
such as `with types; nullOr (enum [ "foo" "bar" ])` or `with types;
listOf (enum [ "foo" "bar" ])`.

## Related cairns

- [[nix-reference]]
