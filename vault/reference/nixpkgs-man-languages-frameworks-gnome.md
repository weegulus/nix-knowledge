---
source: cairns/nixpkgs-man-languages-frameworks-gnome.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gnome

> nixpkgs manual, languages-frameworks/gnome.section.md: Packaging GNOME applications -- Programs in the GNOME universe are written in various languages but they all use GObject-based libraries like GLib, GTK or GStreamer.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gnome.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-gnome-packaging

## Packaging GNOME applications {#ssec-gnome-packaging}

Programs in the GNOME universe are written in various languages but they all use GObject-based libraries like GLib, GTK or GStreamer. These libraries are often modular, relying on looking into certain directories to find their modules. However, due to Nix’s specific file system organization, this will fail without our intervention. Fortunately, the libraries usually allow overriding the directories through environment variables, either natively or thanks to a patch in nixpkgs. [Wrapping](#fun-wrapProgram) the executables to ensure correct paths are available to the application constitutes a significant part of packaging a modern desktop application. In this section, we will describe various modules needed by such applications, environment variables needed to make the modules load, and finally a script that will do the work for us.

## Related cairns

- [[nix-reference]]
