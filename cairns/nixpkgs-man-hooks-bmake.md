+++
name = "nixpkgs-man-hooks-bmake"
description = "nixpkgs manual, hooks/bmake.section.md: bmake -- bmake is the portable variant of NetBSD `make` utility."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/bmake.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#bmake-hook

# bmake {#bmake-hook}

[bmake](https://www.crufty.net/help/sjg/bmake.html) is the portable variant of
NetBSD `make` utility.

In Nixpkgs, `bmake` comes with a hook that overrides the default build, check,
install and dist phases.
