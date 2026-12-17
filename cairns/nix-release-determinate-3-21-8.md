+++
name = "nix-release-determinate-3-21-8"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.21.8 -- * Based on upstream Nix 2.34.8."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-21-8"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.21.8 (2026-07-20)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.21.8.md`

# Release 3.21.8 (2026-07-20)

* Based on [upstream Nix 2.34.8](../release-notes/rl-2.34.md).

## Bug fixes
* Fix libgit2 ll_find_delta leaking worker threads by @edolstra in [DeterminateSystems/nix-src#568](https://github.com/DeterminateSystems/nix-src/pull/568)
* Don't report SIGQUIT to Sentry by @edolstra in [DeterminateSystems/nix-src#570](https://github.com/DeterminateSystems/nix-src/pull/570)
* Don't abort if NIX_GET_COMPLETIONS is out of range by @edolstra in [DeterminateSystems/nix-src#571](https://github.com/DeterminateSystems/nix-src/pull/571)


**Full Changelog**: [v3.21.7...v3.21.8](https://github.com/DeterminateSystems/nix-src/compare/v3.21.7...v3.21.8)
