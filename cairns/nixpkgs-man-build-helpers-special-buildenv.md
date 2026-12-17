+++
name = "nixpkgs-man-build-helpers-special-buildenv"
description = "nixpkgs manual, build-helpers/special/buildenv.section.md: buildEnv -- `buildEnv` constructs a derivation containing directories and symbolic links, which resembles the profile layout where a list of derivations or store paths a..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/buildenv.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-buildEnv

# buildEnv {#sec-buildEnv}

`buildEnv` constructs a derivation containing directories and symbolic links, which resembles the profile layout where a list of derivations or store paths are installed.

Unlike [`symlinkJoin`](#trivial-builder-symlinkJoin), `buildEnv` takes special care of the outputs to link and checks for content collisions across the paths by default.
A common use case for `buildEnv` is constructing environment wrappers, such as an interpreter with modules or a program with extensions.
For example, [`python.withPackage`](#attributes-on-interpreters-packages) is based on `buildEnv`.
