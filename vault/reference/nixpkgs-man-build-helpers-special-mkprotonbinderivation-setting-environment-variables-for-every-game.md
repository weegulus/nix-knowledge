---
source: cairns/nixpkgs-man-build-helpers-special-mkprotonbinderivation-setting-environment-variables-for-every-game.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkprotonbinderivation-setting-environment-variables-for-every-game

> nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Setting environment variables for every game --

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

## Related cairns

- [[nix-reference]]
