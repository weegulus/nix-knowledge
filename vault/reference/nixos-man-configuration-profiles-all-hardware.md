---
source: cairns/nixos-man-configuration-profiles-all-hardware.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-all-hardware

> NixOS manual, configuration/profiles/all-hardware.section.md: All Hardware -- Enables all hardware supported by NixOS: i.e., all firmware is included, and all devices from which one may boot are enabled in the initrd.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/all-hardware.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-all-hardware

# All Hardware {#sec-profile-all-hardware}

Enables all hardware supported by NixOS: i.e., all firmware is included, and
all devices from which one may boot are enabled in the initrd. Its primary
use is in the NixOS installation CDs.

The enabled kernel modules include support for SATA and PATA, SCSI
(partially), USB, Firewire (untested), Virtio (QEMU, KVM, etc.), VMware, and
Hyper-V. Additionally, [](#opt-hardware.enableAllFirmware) is
enabled, and the firmware for the ZyDAS ZD1211 chipset is specifically
installed.

## Related cairns

- [[nix-reference]]
