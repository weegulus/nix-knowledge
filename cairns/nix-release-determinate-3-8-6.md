+++
name = "nix-release-determinate-3-8-6"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.8.6 -- * Based on upstream Nix 2.30.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-8-6"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.8.6 (2025-08-19)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.8.6.md`

# Release 3.8.6 (2025-08-19)

* Based on [upstream Nix 2.30.2](../release-notes/rl-2.30.md).

## What's Changed
* Auto update release notes by @grahamc in [DeterminateSystems/nix-src#170](https://github.com/DeterminateSystems/nix-src/pull/170)
* Use WAL mode for SQLite cache databases (2nd attempt) by @edolstra in [DeterminateSystems/nix-src#167](https://github.com/DeterminateSystems/nix-src/pull/167)
* Enable parallel marking in boehm-gc by @edolstra in [DeterminateSystems/nix-src#168](https://github.com/DeterminateSystems/nix-src/pull/168)
* BasicClientConnection::queryPathInfo(): Don't throw exception for invalid paths by @edolstra in [DeterminateSystems/nix-src#172](https://github.com/DeterminateSystems/nix-src/pull/172)
* Fix queryPathInfo() negative caching by @edolstra in [DeterminateSystems/nix-src#173](https://github.com/DeterminateSystems/nix-src/pull/173)
* forceDerivation(): Wait for async path write after forcing value by @edolstra in [DeterminateSystems/nix-src#176](https://github.com/DeterminateSystems/nix-src/pull/176)


**Full Changelog**: [v3.8.5...v3.8.6](https://github.com/DeterminateSystems/nix-src/compare/v3.8.5...v3.8.6)
