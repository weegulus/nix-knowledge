---
source: cairns/nixos-man-configuration-nfs-file-systems-automounting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-nfs-file-systems-automounting

> NixOS manual, configuration/nfs-file-systems.section.md: Automounting -- To have NFS filesystems mounted on-demand instead of at boot, add the `noauto` and `x-systemd.automount` options:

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

## Related cairns

- [[nix-reference]]
