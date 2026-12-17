+++
name = "nixos-man-configuration-profiles-minimal"
description = "NixOS manual, configuration/profiles/minimal.section.md: Minimal -- This profile defines a small NixOS configuration."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/minimal.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-profile-minimal

# Minimal {#sec-profile-minimal}

This profile defines a small NixOS configuration. It does not contain any
graphical stuff. It's a very short file that sets the supported locales
to only support the user-selected locale, and
[disables packages' documentation](#opt-documentation.enable).
