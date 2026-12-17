---
source: cairns/nixos-man-configuration-profiles-qemu-guest.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-qemu-guest

> NixOS manual, configuration/profiles/qemu-guest.section.md: QEMU Guest -- This profile contains common configuration for virtual machines running under QEMU (using virtio).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/qemu-guest.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-qemu-guest

# QEMU Guest {#sec-profile-qemu-guest}

This profile contains common configuration for virtual machines running under
QEMU (using virtio).

It makes virtio modules available on the initrd and sets the system time from
the hardware clock to work around a bug in qemu-kvm.

## Related cairns

- [[nix-reference]]
