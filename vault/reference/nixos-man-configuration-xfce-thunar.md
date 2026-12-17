---
source: cairns/nixos-man-configuration-xfce-thunar.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-xfce-thunar

> NixOS manual, configuration/xfce.chapter.md: Thunar -- Thunar (the Xfce file manager) is automatically enabled when Xfce is enabled.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/xfce.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-xfce-thunar-plugins

## Thunar {#sec-xfce-thunar-plugins}

Thunar (the Xfce file manager) is automatically enabled when Xfce is
enabled. To enable Thunar without enabling Xfce, use the configuration
option [](#opt-programs.thunar.enable) instead of adding
`pkgs.thunar` to [](#opt-environment.systemPackages).

If you'd like to add extra plugins to Thunar, add them to
[](#opt-programs.thunar.plugins). You shouldn't just add them to
[](#opt-environment.systemPackages).

## Related cairns

- [[nix-reference]]
