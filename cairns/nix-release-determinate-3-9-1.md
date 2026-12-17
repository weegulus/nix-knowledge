+++
name = "nix-release-determinate-3-9-1"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.9.1 -- - Based on upstream Nix 2.30.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-9-1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.9.1 (2025-08-28)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.9.1.md`

# Release 3.9.1 (2025-08-28)

- Based on [upstream Nix 2.30.2](../release-notes/rl-2.30.md).

### A useful `nix flake init` template default

Nix's default flake template is [extremely bare bones](https://github.com/NixOS/templates/blob/ad0e221dda33c4b564fad976281130ce34a20cb9/trivial/flake.nix), and not a useful starting point.

Deteminate Nix now uses [a more fleshed out default template](https://github.com/DeterminateSystems/flake-templates/blob/8af99b99627da41f16897f60eb226db30c775e76/default/flake.nix), including targeting multiple systems.

PR: [DeterminateSystems/nix-src#180](https://github.com/DeterminateSystems/nix-src/pull/180)

### Build cancellation is repaired on macOS

A recent macOS update changed how signals are handled by Nix and broke using Ctrl-C to stop a build.
Determinate Nix on macOS correctly handles these signals and stops the build.

PR: [DeterminateSystems/nix-src#184](https://github.com/DeterminateSystems/nix-src/pull/184)

**Full Changelog**: [v3.9.0...v3.9.1](https://github.com/DeterminateSystems/nix-src/compare/v3.9.0...v3.9.1)
