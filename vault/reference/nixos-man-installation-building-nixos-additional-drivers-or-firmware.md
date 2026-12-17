---
source: cairns/nixos-man-installation-building-nixos-additional-drivers-or-firmware.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-nixos-additional-drivers-or-firmware

> NixOS manual, installation/building-nixos.chapter.md: Additional drivers or firmware -- If you need additional (non-distributable) drivers or firmware in the installer, you might want to extend these configurations.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-nixos.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-building-image-drivers

## Additional drivers or firmware {#sec-building-image-drivers}

If you need additional (non-distributable) drivers or firmware in the
installer, you might want to extend these configurations.

For example, to build the GNOME graphical installer ISO, but with support for
certain WiFi adapters present in some MacBooks, you can create the following
file at `modules/installer/cd-dvd/installation-cd-graphical-gnome-macbook.nix`:

```nix
{ config, ... }:

{
  imports = [ ./installation-cd-graphical-gnome.nix ];

  boot.initrd.kernelModules = [ "wl" ];

  boot.kernelModules = [
    "kvm-intel"
    "wl"
  ];
  boot.extraModulePackages = [ config.boot.kernelPackages.broadcom_sta ];
}
```

Then build it like in the example above:

```ShellSession
$ git clone https://github.com/NixOS/nixpkgs.git
$ cd nixpkgs/nixos
$ export NIXPKGS_ALLOW_UNFREE=1
$ nix-build -A config.system.build.isoImage -I nixos-config=modules/installer/cd-dvd/installation-cd-graphical-gnome-macbook.nix default.nix
```

## Related cairns

- [[nix-reference]]
