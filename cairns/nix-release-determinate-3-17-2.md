+++
name = "nix-release-determinate-3-17-2"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.17.2 -- * Based on upstream Nix 2.33.3."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-17-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.17.2 (2026-03-27)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.17.2.md`

# Release 3.17.2 (2026-03-27)

* Based on [upstream Nix 2.33.3](../release-notes/rl-2.33.md).

## What's Changed

### Bug fixes

* Cache `getLegacyGitAccessor()`. [DeterminateSystems/nix-src#396](https://github.com/DeterminateSystems/nix-src/pull/396)
* Don't destroy `windowSize` mutex. [DeterminateSystems/nix-src#397](https://github.com/DeterminateSystems/nix-src/pull/397)
* When doing concurrent substitutions of the same path, download only once. [DeterminateSystems/nix-src#398](https://github.com/DeterminateSystems/nix-src/pull/398)
* `builtins.getFlake`: Handle `path:<p>` where *p* has a discarded string context. [DeterminateSystems/nix-src#402](https://github.com/DeterminateSystems/nix-src/pull/402)
* Ensure `_interruptCallbacks` is alive while `signalHandlerThread` is running. [DeterminateSystems/nix-src#403](https://github.com/DeterminateSystems/nix-src/pull/403)
* Fix assertion failure in `nix::BuiltPath::toRealisedPaths()`. [DeterminateSystems/nix-src#401](https://github.com/DeterminateSystems/nix-src/pull/401)

**Full Changelog**: [v3.17.1...v3.17.2](https://github.com/DeterminateSystems/nix-src/compare/v3.17.1...v3.17.2)
