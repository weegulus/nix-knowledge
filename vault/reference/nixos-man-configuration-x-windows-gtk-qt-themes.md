---
source: cairns/nixos-man-configuration-x-windows-gtk-qt-themes.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-x-windows-gtk-qt-themes

> NixOS manual, configuration/x-windows.chapter.md: GTK/Qt themes -- GTK themes can be installed either to user profile or system-wide (via `environment.systemPackages`).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/x-windows.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-x11-gtk-and-qt-themes

## GTK/Qt themes {#sec-x11-gtk-and-qt-themes}

GTK themes can be installed either to user profile or system-wide (via
`environment.systemPackages`). To make Qt 5 applications look similar to
GTK ones, you can use the following configuration:

```nix
{
  qt.enable = true;
  qt.platformTheme = "gtk2";
  qt.style = "gtk2";
}
```

## Related cairns

- [[nix-reference]]
