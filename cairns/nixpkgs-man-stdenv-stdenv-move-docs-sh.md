+++
name = "nixpkgs-man-stdenv-stdenv-move-docs-sh"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `move-docs.sh` -- This setup hook moves any installed documentation to the `/share` subdirectory directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#move-docs.sh

### `move-docs.sh` {#move-docs.sh}

This setup hook moves any installed documentation to the `/share` subdirectory directory. This includes the man, doc and info directories. This is needed for legacy programs that do not know how to use the `share` subdirectory.
