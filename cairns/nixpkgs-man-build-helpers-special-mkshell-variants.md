+++
name = "nixpkgs-man-build-helpers-special-mkshell-variants"
description = "nixpkgs manual, build-helpers/special/mkshell.section.md: Variants -- `pkgs.mkShellNoCC` is a variant that uses `stdenvNoCC` instead of `stdenv` as base environment."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkshell.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkShell-variants

## Variants {#sec-pkgs-mkShell-variants}

`pkgs.mkShellNoCC` is a variant that uses `stdenvNoCC` instead of `stdenv` as base environment. This is useful if no C compiler is needed in the shell environment.
