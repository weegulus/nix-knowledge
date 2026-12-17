---
source: cairns/nixpkgs-man-packages-friction-graphics-wayland-support.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-friction-graphics-wayland-support

> nixpkgs manual, packages/friction-graphics.section.md: Wayland support -- Upstream explicitly forces X11 (XCB) on Linux due to incomplete Wayland support (fullscreen does not work, some mouse interactions are broken).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/friction-graphics.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#friction-graphics-wayland

## Wayland support {#friction-graphics-wayland}

Upstream explicitly forces X11 (XCB) on Linux due to incomplete Wayland support (fullscreen does not work, some mouse interactions are broken).
This means the application runs under XWayland by default and does not respect compositor-level HiDPI scaling.

To enable native Wayland support, removing the forced X11 override:

```nix
friction-graphics.override { enableWayland = true; }
```

## Related cairns

- [[nix-reference]]
