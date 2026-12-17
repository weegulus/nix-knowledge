---
source: cairns/nixos-man-installation-building-nixos-practical-instructions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-nixos-practical-instructions

> NixOS manual, installation/building-nixos.chapter.md: Practical Instructions -- To build an ISO image for the channel `nixos-unstable`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-nixos.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-building-image-instructions

## Practical Instructions {#sec-building-image-instructions}

To build an ISO image for the channel `nixos-unstable`:

```ShellSession
$ git clone https://github.com/NixOS/nixpkgs.git
$ cd nixpkgs/nixos
$ git switch nixos-unstable
$ nix-build -A config.system.build.isoImage -I nixos-config=modules/installer/cd-dvd/installation-cd-minimal.nix default.nix
```

To check the content of an ISO image, mount it like so:

```ShellSession
# mount -o loop -t iso9660 ./result/iso/nixos-image-25.05pre-git-x86_64-linux.iso /mnt/iso
```

## Related cairns

- [[nix-reference]]
