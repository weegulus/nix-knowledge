+++
name = "nixpkgs-man-stdenv-stdenv-move-lib64-sh"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `move-lib64.sh` -- This setup hook moves any libraries installed in the `lib64/` subdirectory into `lib/`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#move-lib64.sh

### `move-lib64.sh` {#move-lib64.sh}

This setup hook moves any libraries installed in the `lib64/` subdirectory into `lib/`. In addition, a link is provided from `lib64/` to `lib/` for compatibility.
