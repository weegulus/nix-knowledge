---
source: cairns/nixos-man-configuration-profiles-graphical.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-graphical

> NixOS manual, configuration/profiles/graphical.section.md: Graphical -- Defines a NixOS configuration with the Plasma 6 desktop.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/graphical.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-graphical

# Graphical {#sec-profile-graphical}

Defines a NixOS configuration with the Plasma 6 desktop. It's used by the
graphical installation CD.

It sets [](#opt-services.xserver.enable),
[](#opt-services.displayManager.sddm.enable),
[](#opt-services.desktopManager.plasma6.enable),
and [](#opt-services.libinput.enable) to true. It also
includes glxinfo and firefox in the system packages list.

## Related cairns

- [[nix-reference]]
