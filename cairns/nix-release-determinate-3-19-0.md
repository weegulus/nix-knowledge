+++
name = "nix-release-determinate-3-19-0"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.19.0 -- * Based on upstream Nix 2.34.6."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-19-0"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.19.0 (2026-04-28)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.19.0.md`

# Release 3.19.0 (2026-04-28)

* Based on [upstream Nix 2.34.6](../release-notes/rl-2.34.md).

## What's Changed

### Update to upstream Nix 2.34

Determinate Nix is now based on [upstream Nix 2.34](../release-notes/rl-2.34.md), which includes a large number of bug fixes and improvements.

### Provenance is preserved when copying paths to the daemon

Previously, `nix copy` would not forward provenance information to the recipient.

This has been fixed, such that building a derivation on machine A and `nix copy`ing it to machine B will show the same provenance.

PR: [DeterminateSystems/nix-src#399](https://github.com/DeterminateSystems/nix-src/pull/399)


**Full Changelog**: [v3.18.1...v3.19.0](https://github.com/DeterminateSystems/nix-src/compare/v3.18.1...v3.19.0)
