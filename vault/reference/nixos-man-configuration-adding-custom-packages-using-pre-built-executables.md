---
source: cairns/nixos-man-configuration-adding-custom-packages-using-pre-built-executables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-adding-custom-packages-using-pre-built-executables

> NixOS manual, configuration/adding-custom-packages.section.md: Using pre-built executables -- Most pre-built executables will not work on NixOS.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/adding-custom-packages.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-custom-packages-prebuilt

## Using pre-built executables {#sec-custom-packages-prebuilt}

Most pre-built executables will not work on NixOS. There are two notable
exceptions: flatpaks and AppImages. For flatpaks see the [dedicated
section](#module-services-flatpak). AppImages can run "as-is" on NixOS.

First you need to enable AppImage support: add to `/etc/nixos/configuration.nix`

```nix
{
  programs.appimage.enable = true;
  programs.appimage.binfmt = true;
}
```

Then you can run the AppImage "as-is" or with `appimage-run foo.appimage`.

If there are shared libraries missing add them with

```nix
{
  programs.appimage.package = pkgs.appimage-run.override {
    extraPkgs = pkgs: [
      # missing libraries here, e.g.: `pkgs.libepoxy`
    ];
  };
}
```

To make other pre-built executables work on NixOS, you need to package them
with Nix and special helpers like `autoPatchelfHook` or `buildFHSEnv`. See
the [Nixpkgs manual](https://nixos.org/nixpkgs/manual) for details. This
is complex and often doing a source build is easier.

## Related cairns

- [[nix-reference]]
