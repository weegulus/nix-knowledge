+++
name = "nixos-man-configuration-nfs-file-systems-automounting"
description = "NixOS manual, configuration/nfs-file-systems.section.md: Automounting -- To have NFS filesystems mounted on-demand instead of at boot, add the `noauto` and `x-systemd.automount` options:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/nfs-file-systems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nfs-automount

## Automounting {#sec-nfs-automount}

To have NFS filesystems mounted on-demand instead of at boot, add the `noauto` and `x-systemd.automount` options:

```nix
{
  fileSystems."/mnt/data" = {
    device = "server.example.com:/export/data";
    fsType = "nfs";
    options = [
      "noauto"
      "x-systemd.automount"
    ];
  };
}
```
