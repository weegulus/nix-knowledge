+++
name = "nixpkgs-man-packages-kakoune"
description = "nixpkgs manual, packages/kakoune.section.md: Kakoune -- Kakoune can be built to autoload plugins:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/kakoune.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-kakoune

# Kakoune {#sec-kakoune}

Kakoune can be built to autoload plugins:

```nix
(kakoune.override { plugins = with pkgs.kakounePlugins; [ parinfer-rust ]; })
```
