+++
name = "nixpkgs-man-languages-frameworks-beam-how-to-install-beam-packages"
description = "nixpkgs manual, languages-frameworks/beam.section.md: How to Install BEAM Packages -- To use any of these builders in your environment, refer to them by their attribute path under `beamPackages` (or another BEAM package set), e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/beam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#how-to-install-beam-packages

## How to Install BEAM Packages {#how-to-install-beam-packages}

To use any of these builders in your environment, refer to them by their attribute path under `beamPackages` (or another BEAM package set), e.g. `beamPackages.rebar3`:

::: {.example #ex-beam-ephemeral-shell}
