+++
name = "nixpkgs-man-stdenv-meta-licenses"
description = "nixpkgs manual, stdenv/meta.chapter.md: Licenses -- When available, use a value from `lib.licenses` defined in `nixpkgs/lib/licenses/licenses.nix`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-meta-license

## Licenses {#sec-meta-license}

When available, use a value from `lib.licenses` defined in [`nixpkgs/lib/licenses/licenses.nix`](https://github.com/NixOS/nixpkgs/blob/master/lib/licenses/licenses.nix).
Otherwise, a custom license can be defined using `lib.licenses.mkLicense`.
