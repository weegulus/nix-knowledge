+++
name = "nixpkgs-man-hooks-just-installphase"
description = "nixpkgs manual, hooks/just.section.md: `installPhase` -- This phase attempts to invoke the `just install` recipe."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/just.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#just-hook-installPhase

## `installPhase` {#just-hook-installPhase}

This phase attempts to invoke the `just install` recipe.

[]{#just-hook-dontUseJustInstall} This behavior can be disabled by setting `dontUseJustInstall` to `true`.
