---
source: cairns/nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-from-a-terminal-af1665.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-from-a-terminal-af1665

> NixOS manual, installation/installing-usb.section.md: Creating bootable USB flash drive from a Terminal on macOS -- 1.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing-usb.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-booting-from-usb-macos

## Creating bootable USB flash drive from a Terminal on macOS {#sec-booting-from-usb-macos}

1. Plug in the USB flash drive.
2. Find the corresponding device with `diskutil list`. You can distinguish them
   by their size.
3. Make sure all partitions on the device are properly unmounted. Replace `diskX`
   with your device (e.g. `disk1`).

  ```ShellSession
  diskutil unmountDisk diskX
  ```

4. Then use the `dd` utility to write the image to the USB flash drive.

  ```ShellSession
  sudo dd if=<path-to-image> of=/dev/rdiskX bs=4m
  ```

  After `dd` completes, a GUI dialog "The disk
  you inserted was not readable by this computer" will pop up, which can
  be ignored.

  ::: {.note}
  Using the 'raw' `rdiskX` device instead of `diskX` with dd completes in
  minutes instead of hours.
  :::

5. Eject the disk when it is finished.

  ```ShellSession
  diskutil eject /dev/diskX
  ```

## Related cairns

- [[nix-reference]]
