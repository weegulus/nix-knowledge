+++
name = "nix-alt-determinate-nix"
description = "Determinate Nix -- cppnix-fork (downstream), last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork-downstream"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Determinate Nix

class: cppnix-fork (downstream) | report status: active | runnable CLI: yes | in nixpkgs: no (`determinate-nixd` absent)

live repo status, read 2026-12-08T04:00:27Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T00:15:26Z", "last_commit": "2026-12-07T16:51:47Z", "default_branch": "main", "stars": 97, "fork_of": "NixOS/nix", "license": "LGPL-2.1"}`

## discovery report entry

- **URLs:** https://github.com/DeterminateSystems/nix-src, docs https://docs.determinate.systems/determinate-nix/, installer flake https://github.com/DeterminateSystems/determinate
- **Language / license:** C++. The nix-src repo is LGPL-2.1 (GH API). License of **Determinate Nixd** is not stated in the docs. Discourse commenters call it closed-source/proprietary, but no Determinate Systems statement confirms this (https://discourse.nixos.org/t/announcing-determinate-nix/54709). UNKNOWN.
- **Status:** active. GH API `pushed_at` 2026-12-08, last commit `59ec5e4334` 2026-12-07T16:51:47Z. It is a GitHub fork of NixOS/nix.
- **What it replaces:** the "downstream distribution of Nix… continuously rebased against" upstream. It adds Determinate Nixd, a daemon handling config and certificates (nix-src README).
- **Compatibility:** "fully compatible with and includes everything in upstream Nix" (docs).
- **Features:** lazy trees, parallel evaluation, experimental WebAssembly builtins, native Linux builder on macOS, flake schemas (docs page; blog https://determinate.systems/blog/builtins-wasm/ seen in the HN sweep).
- **CLI / nixpkgs:** yes, via installer. nixpkgs has no `determinate-nixd` attr.
- **Backer:** Determinate Systems (company). Announced 2024-10-21 by Luc Perkins (Discourse thread above).
