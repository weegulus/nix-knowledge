---
source: cairns/nixos-man-configuration-profiles-headless.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-headless

> NixOS manual, configuration/profiles/headless.section.md: Headless -- Common configuration for headless machines (e.g., Amazon EC2 instances).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/headless.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-headless

# Headless {#sec-profile-headless}

Common configuration for headless machines (e.g., Amazon EC2 instances).

Disables serial consoles,
[emergency mode](#opt-systemd.enableEmergencyMode),
[grub splash images](#opt-boot.loader.grub.splashImage)
and configures the kernel to reboot automatically on panic.

## Related cairns

- [[nix-reference]]
