---
source: cairns/nixos-man-development-testing-installer.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-testing-installer

> NixOS manual, development/testing-installer.chapter.md: Testing the Installer -- Building, burning, and booting from an installation CD is rather tedious, so here is a quick way to see if the installer works properly:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/testing-installer.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#ch-testing-installer

# Testing the Installer {#ch-testing-installer}

Building, burning, and booting from an installation CD is rather
tedious, so here is a quick way to see if the installer works properly:

```ShellSession
# mount -t tmpfs none /mnt
# nixos-generate-config --root /mnt
$ nix-build '<nixpkgs>' -A nixos-install
# ./result/bin/nixos-install
```

To start a login shell in the new NixOS installation in `/mnt`:

```ShellSession
$ nix-build '<nixpkgs>' -A nixos-enter
# ./result/bin/nixos-enter
```

## Related cairns

- [[nix-reference]]
