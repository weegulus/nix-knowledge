+++
name = "nixpkgs-man-packages-krita-installing-binary-plugins"
description = "nixpkgs manual, packages/krita.section.md: Installing binary plugins -- You can choose what plugins are added to Krita by overriding the `binaryPlugins` attribute."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/krita.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#krita-install-binary-plugins

### Installing binary plugins {#krita-install-binary-plugins}

You can choose what plugins are added to Krita by overriding the
`binaryPlugins` attribute.

If you want to add plugins instead of replacing, you can read the
list of previous plugins via `pkgs.krita.binaryPlugins`:

```nix
(pkgs.krita.override (old: {
  binaryPlugins = old.binaryPlugins ++ [ your-plugin ];
}))
```
