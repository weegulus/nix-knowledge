+++
name = "nix-release-determinate-3-16-1"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.16.1 -- * Based on upstream Nix 2.33.3."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-16-1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.16.1 (2026-02-22)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.16.1.md`

# Release 3.16.1 (2026-02-22)

* Based on [upstream Nix 2.33.3](../release-notes/rl-2.33.md).

## What's Changed

### `nix store info` now correctly support `--refresh` and `--offline`

Previously, Nix had a hard-coded TTL of seven days.
Determinate Nix moved that TTL to a new setting `narinfo-cache-meta-ttl` and now `nix store info` respects the `--refresh` and `--offline` flags.

This change makes it possible to freshly validate authenticating to a remote store.

PR: [DeterminateSystems/nix-src#355](https://github.com/DeterminateSystems/nix-src/pull/355)

### Corrected `builtins.hashString` behavior under lazy trees

`builtins.hashString` now devirtualizes lazy paths, making the hash result stable.

PR: [DeterminateSystems/nix-src#360](https://github.com/DeterminateSystems/nix-src/pull/360)



**Full Changelog**: [v3.16.0...v3.16.1](https://github.com/DeterminateSystems/nix-src/compare/v3.16.0...v3.16.1)
