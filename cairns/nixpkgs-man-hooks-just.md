+++
name = "nixpkgs-man-hooks-just"
description = "nixpkgs manual, hooks/just.section.md: `just` -- This setup hook attempts to use the `just` command runner to build, check, and install the package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/just.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#just-hook

# `just` {#just-hook}

This setup hook attempts to use [the `just` command runner](https://just.systems/man/en/) to build, check, and install the package. The hook overrides `buildPhase`, `checkPhase`, and `installPhase` by default.

[]{#just-hook-justFlags} The `justFlags` variable can be set to a list of strings to add additional flags passed to all invocations of `just`.
