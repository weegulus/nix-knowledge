+++
name = "nixos-man-development-linking-nixos-tests-to-packages"
description = "NixOS manual, development/linking-nixos-tests-to-packages.section.md: Linking NixOS tests to packages -- You can link NixOS module tests to the packages that they exercised, so that the tests can be run automatically during code review when the package gets chan..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/linking-nixos-tests-to-packages.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-linking-nixos-tests-to-packages

# Linking NixOS tests to packages {#sec-linking-nixos-tests-to-packages}

You can link NixOS module tests to the packages that they exercised,
so that the tests can be run automatically during code review when the package gets changed.
This is
[described in the nixpkgs manual](https://nixos.org/manual/nixpkgs/stable/#ssec-nixos-tests-linking).
