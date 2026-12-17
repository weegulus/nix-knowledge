+++
name = "nixpkgs-man-hooks-scons"
description = "nixpkgs manual, hooks/scons.section.md: scons -- Overrides the build, install, and check phases."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/scons.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#scons

# scons {#scons}

Overrides the build, install, and check phases. This uses the scons build system as a replacement for make. scons does not provide a configure phase, so everything is managed at build and install time.
