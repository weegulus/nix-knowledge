---
source: cairns/nixos-man-configuration-profiles-docker-container.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-docker-container

> NixOS manual, configuration/profiles/docker-container.section.md: Docker Container -- This is the profile from which the Docker images are generated.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/docker-container.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-docker-container

# Docker Container {#sec-profile-docker-container}

This is the profile from which the Docker images are generated. It prepares a
working system by importing the [Minimal](#sec-profile-minimal) and
[Clone Config](#sec-profile-clone-config) profiles, and
setting appropriate configuration options that are useful inside a container
context, like [](#opt-boot.isContainer).

## Related cairns

- [[nix-reference]]
