+++
name = "nixpkgs-man-stdenv-stdenv-move-sbin-sh"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `move-sbin.sh` -- This setup hook moves any binaries installed in the `sbin/` subdirectory into `bin/`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#move-sbin.sh

### `move-sbin.sh` {#move-sbin.sh}

This setup hook moves any binaries installed in the `sbin/` subdirectory into `bin/`. In addition, a link is provided from `sbin/` to `bin/` for compatibility.
