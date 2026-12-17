+++
name = "nixpkgs-man-using-overrides"
description = "nixpkgs manual, using/overrides.chapter.md: Overriding -- Sometimes one wants to override parts of `nixpkgs`, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/overrides.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#chap-overrides

# Overriding {#chap-overrides}

Sometimes one wants to override parts of `nixpkgs`, e.g. derivation attributes, the results of derivations.

These functions are used to make changes to packages, returning only single packages. [Overlays](#chap-overlays), on the other hand, can be used to combine the overridden packages across the entire package set of Nixpkgs.
