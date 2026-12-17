---
source: cairns/nixpkgs-man-packages-opengl-nixos-desktop.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-opengl-nixos-desktop

> nixpkgs manual, packages/opengl.section.md: NixOS Desktop -- The NixOS desktop or other non-headless configurations are the primary target for OpenGL libraries and applications.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/opengl.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#nixos-desktop

## NixOS Desktop {#nixos-desktop}

The NixOS desktop or other non-headless configurations are the primary target for OpenGL libraries and applications. The current solution for discovering which drivers are available is based on [libglvnd](https://gitlab.freedesktop.org/glvnd/libglvnd). `libglvnd` performs "vendor-neutral dispatch", trying a variety of techniques to find the system's GL implementation. In practice, this will be either via standard GLX for X11 users or EGL for Wayland users, and supporting either NVIDIA or Mesa extensions.

## Related cairns

- [[nix-reference]]
