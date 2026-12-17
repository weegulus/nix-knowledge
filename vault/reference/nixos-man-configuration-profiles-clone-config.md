---
source: cairns/nixos-man-configuration-profiles-clone-config.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-clone-config

> NixOS manual, configuration/profiles/clone-config.section.md: Clone Config -- This profile is used in installer images.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/clone-config.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-clone-config

# Clone Config {#sec-profile-clone-config}

This profile is used in installer images. It provides an editable
configuration.nix that imports all the modules that were also used when
creating the image in the first place. As a result it allows users to edit
and rebuild the live-system.

On images where the installation media also becomes an installation target,
copying over `configuration.nix` should be disabled by
setting `installer.cloneConfig` to `false`.
For example, this is done in `sd-image-aarch64-installer.nix`.

## Related cairns

- [[nix-reference]]
