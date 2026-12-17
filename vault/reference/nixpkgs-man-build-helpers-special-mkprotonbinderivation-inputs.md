---
source: cairns/nixpkgs-man-build-helpers-special-mkprotonbinderivation-inputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkprotonbinderivation-inputs

> nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Inputs -- `variants` (Attribute set; _required_) : The release for each supported system, as an attribute set mapping a system to `{ src; toolName; }`: - `src`: the un...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkProtonBinDerivation-inputs

## Inputs {#sec-pkgs-mkProtonBinDerivation-inputs}

`variants` (Attribute set; _required_)

: The release for each supported system, as an attribute set mapping a system to `{ src; toolName; }`:

  - `src`: the unpacked release, usually from `fetchzip`.
  - `toolName`: the name of the tool in the release's `compatibilitytool.vdf`.

  `variants` is not passed on to the derivation, so changing the release for one system does not rebuild the others.
  As a consequence it can't be changed with `overrideAttrs`; override `src` and `toolName` instead.

  `meta.platforms` defaults to the systems listed in `variants`.

`steamDisplayName` (String; _optional_)

: The name shown in Steam.
  Can be changed with `overrideAttrs`, which is useful to install several versions of a tool side by side.

  _Default value:_ `pname`.

`userSettings` (Attribute set of strings; _optional_)

: Environment variables written to the tool's `user_settings.py`, which Proton applies to every game run with it.
  Variables already set in the environment, for example in a game's launch options, take precedence.
  Only has an effect on tools that ship a `proton` script.
  Can be changed with `overrideAttrs`.

  _Default value:_ `{ }`, which writes no `user_settings.py`.

## Related cairns

- [[nix-reference]]
