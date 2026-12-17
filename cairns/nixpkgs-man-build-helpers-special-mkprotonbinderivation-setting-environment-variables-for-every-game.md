+++
name = "nixpkgs-man-build-helpers-special-mkprotonbinderivation-setting-environment-variables-for-every-game"
description = "nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Setting environment variables for every game --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`

# Setting environment variables for every game

```nix
{ pkgs, ... }:
{
  programs.steam.extraCompatPackages = [
    (pkgs.proton-ge-bin.overrideAttrs {
      userSettings = {
        PROTON_LOG = "1";
        DXVK_HUD = "devinfo,fps";
      };
    })
  ];
}
```

:::
