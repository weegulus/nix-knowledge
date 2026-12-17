---
source: cairns/nixos-man-configuration-nfs-file-systems.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-nfs-file-systems

> NixOS manual, configuration/nfs-file-systems.section.md: NFS File Systems -- [NFS][nfs] (Network File System) allows you to mount directories from remote machines over the network.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/nfs-file-systems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nfs-file-systems

# NFS File Systems {#sec-nfs-file-systems}

[NFS][nfs] (Network File System) allows you to mount directories from remote machines over the network.

[nfs]: https://en.wikipedia.org/wiki/Network_File_System
[nfs-man]: https://man7.org/linux/man-pages/man5/nfs.5.html

To mount NFS filesystems persistently, use the `fileSystems` option:

```nix
{
  fileSystems."/mnt/data" = {
    device = "server.example.com:/export/data";
    fsType = "nfs";
  };
}
```

## Related cairns

- [[nix-reference]]
