+++
name = "nixpkgs-man-build-helpers-special-mkprotonbinderivation-changing-the-name-shown-in-steam"
description = "nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Changing the name shown in Steam --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`

# Changing the name shown in Steam

```nix
{ pkgs, ... }:
{
  programs.steam.extraCompatPackages = [
    (pkgs.proton-ge-bin.overrideAttrs { steamDisplayName = "GE-Proton (Nix)"; })
  ];
}
```

:::

:::{.example #ex-pkgs-mkProtonBinDerivation-userSettings}
