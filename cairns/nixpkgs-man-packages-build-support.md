+++
name = "nixpkgs-man-packages-build-support"
description = "nixpkgs manual, packages/build-support.md: `pkgs.substitute` -- `pkgs.substitute` is a wrapper around the `substitute` Bash function in the standard environment."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/build-support.md`
url: https://nixos.org/manual/nixpkgs/unstable/#pkgs-substitute

## `pkgs.substitute` {#pkgs-substitute}

`pkgs.substitute` is a wrapper around [the `substitute` Bash function](#fun-substitute) in the standard environment.
It replaces strings in `src` as specified by the `substitutions` argument.


:::{.example #ex-pkgs-substitute}
