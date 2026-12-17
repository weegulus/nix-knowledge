+++
name = "nix-release-determinate-3-22-4"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.22.4 -- * Based on upstream Nix 2.35.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-22-4"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.22.4 (2026-09-16)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.22.4.md`

# Release 3.22.4 (2026-09-16)

* Based on [upstream Nix 2.35.2](../release-notes/rl-2.35.md).

## Performance improvements

* Tarball cache performance improvements by @xokdvium in [DeterminateSystems/nix-src#627](https://github.com/DeterminateSystems/nix-src/pull/627)

## Bug fixes
* tests/functional: skip the sentry test when Yama restricts ptrace by @Reasonable-Solutions in [DeterminateSystems/nix-src#625](https://github.com/DeterminateSystems/nix-src/pull/625)
* fetchers/git: negotiate rev-pinned fetches from bucketed refs by @tomberek in [DeterminateSystems/nix-src#628](https://github.com/DeterminateSystems/nix-src/pull/628)
* Fix the Nix < 2.20 NAR hash fallback for inputs with submodules by @joshuaspence in [DeterminateSystems/nix-src#624](https://github.com/DeterminateSystems/nix-src/pull/624)

## New Contributors
* @Reasonable-Solutions made their first contribution in [DeterminateSystems/nix-src#625](https://github.com/DeterminateSystems/nix-src/pull/625)
* @joshuaspence made their first contribution in [DeterminateSystems/nix-src#624](https://github.com/DeterminateSystems/nix-src/pull/624)

**Full Changelog**: [v3.22.3...v3.22.4](https://github.com/DeterminateSystems/nix-src/compare/v3.22.3...v3.22.4)
