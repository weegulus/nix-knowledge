+++
name = "nix-release-determinate-3-5-2"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.5.2 -- * Based on upstream Nix 2.28.3."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-5-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.5.2 (2025-05-12)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/rl-3.5.2.md`

# Release 3.5.2 (2025-05-12)

* Based on [upstream Nix 2.28.3](../release-notes/rl-2.28.md).

## What's Changed
* Fix a regression where narHash was not added to lock files when lazy trees were disabled by @edolstra in [DeterminateSystems/nix-src#63](https://github.com/DeterminateSystems/nix-src/pull/63)

* Tell users a source is corrupted ("cannot read file from tarball: Truncated tar archive detected while reading data"), improving over the previous 'cannot read file from tarball' error by @edolstra in [DeterminateSystems/nix-src#64](https://github.com/DeterminateSystems/nix-src/pull/64)


**Full Changelog**: [v3.5.1...v3.5.2](https://github.com/DeterminateSystems/nix-src/compare/v3.5.1...v3.5.2)
