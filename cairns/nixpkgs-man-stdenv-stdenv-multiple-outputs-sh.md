+++
name = "nixpkgs-man-stdenv-stdenv-multiple-outputs-sh"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `multiple-outputs.sh` -- This setup hook adds configure flags that tell packages to install files into any one of the proper outputs listed in `outputs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#multiple-outputs.sh

### `multiple-outputs.sh` {#multiple-outputs.sh}

This setup hook adds configure flags that tell packages to install files into any one of the proper outputs listed in `outputs`. This behavior can be turned off by setting `setOutputFlags` to false in the derivation environment. See [](#chap-multiple-output) for more information.
