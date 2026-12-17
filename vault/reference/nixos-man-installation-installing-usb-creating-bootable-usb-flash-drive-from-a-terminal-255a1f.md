---
source: cairns/nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-from-a-terminal-255a1f.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-from-a-terminal-255a1f

> NixOS manual, installation/installing-usb.section.md: Creating bootable USB flash drive from a Terminal on Linux -- 1.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing-usb.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-booting-from-usb-linux

## Creating bootable USB flash drive from a Terminal on Linux {#sec-booting-from-usb-linux}

1. Plug in the USB flash drive.
2. Find the corresponding device with `lsblk`. You can distinguish them by
   their size.
3. Make sure all partitions on the device are properly unmounted. Replace `sdX`
   with your device (e.g. `sdb`).

  ```ShellSession
  sudo umount /dev/sdX*
  ```

4. Then use the `dd` utility to write the image to the USB flash drive.

  ```ShellSession
  sudo dd bs=4M conv=fsync oflag=direct status=progress if=<path-to-image> of=/dev/sdX
  ```

## Related cairns

- [[nix-reference]]
