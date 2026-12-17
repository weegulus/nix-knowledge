+++
name = "nixos-man-configuration-profiles-perlless"
description = "NixOS manual, configuration/profiles/perlless.section.md: Perlless -- Render your system completely perlless (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/perlless.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-perlless

# Perlless {#sec-perlless}

Render your system completely perlless (i.e. without the perl interpreter). This
includes a mechanism so that your build fails if it contains a Nix store path
that references the string "perl".
