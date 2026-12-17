+++
name = "nixos-man-configuration-nfs-file-systems-ad-hoc-mounting"
description = "NixOS manual, configuration/nfs-file-systems.section.md: Ad-hoc Mounting -- To mount NFS filesystems ad-hoc using the `mount` command, enable NFS and required RPC services:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/nfs-file-systems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nfs-adhoc

## Ad-hoc Mounting {#sec-nfs-adhoc}

To mount NFS filesystems ad-hoc using the `mount` command, enable NFS and required RPC services:

```nix
{
  boot.supportedFilesystems = [ "nfs" ];
}
```

Then you can mount filesystems manually:

```shell
$ sudo mount -t nfs server.example.com:/export/data /mnt/data
```

For more information on NFS mount options, see the [nfs(5) man page][nfs-man].
