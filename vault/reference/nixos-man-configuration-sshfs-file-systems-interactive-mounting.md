---
source: cairns/nixos-man-configuration-sshfs-file-systems-interactive-mounting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-sshfs-file-systems-interactive-mounting

> NixOS manual, configuration/sshfs-file-systems.section.md: Interactive mounting -- In NixOS, SSHFS is packaged as `sshfs`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/sshfs-file-systems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-sshfs-interactive

## Interactive mounting {#sec-sshfs-interactive}

In NixOS, SSHFS is packaged as `sshfs`.
Once installed, mounting a directory interactively is simple as running:
```ShellSession
$ sshfs my-user@example.com:/my-dir /mnt/my-dir
```
Like any other FUSE file system, the directory is unmounted using:
```ShellSession
$ fusermount -u /mnt/my-dir
```

## Related cairns

- [[nix-reference]]
