+++
name = "nixpkgs-man-stdenv-stdenv-audit-tmpdir-sh"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `audit-tmpdir.sh` -- This verifies that no references are left from the install binaries to the directory used to build those binaries."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#audit-tmpdir.sh

### `audit-tmpdir.sh` {#audit-tmpdir.sh}

This verifies that no references are left from the install binaries to the directory used to build those binaries. This ensures that the binaries do not need things outside the Nix store. This is currently supported in Linux only.
