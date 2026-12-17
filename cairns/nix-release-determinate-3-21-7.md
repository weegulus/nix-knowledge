+++
name = "nix-release-determinate-3-21-7"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.21.7 -- * Based on upstream Nix 2.34.8."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-21-7"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.21.7 (2026-07-15)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.21.7.md`

# Release 3.21.7 (2026-07-15)

* Based on [upstream Nix 2.34.8](../release-notes/rl-2.34.md).

## Performance improvement

`nix search` is slightly faster when using parallel evaluation. PR: [DeterminateSystems/nix-src#564](https://github.com/DeterminateSystems/nix-src/pull/564)

## Bug fix

We improved on a bug fix in the previous release to prevent crashes in OpenSSL when Nix exits. PR: [DeterminateSystems/nix-src#566](https://github.com/DeterminateSystems/nix-src/pull/566)

**Full Changelog**: [v3.21.6...v3.21.7](https://github.com/DeterminateSystems/nix-src/compare/v3.21.6...v3.21.7)
