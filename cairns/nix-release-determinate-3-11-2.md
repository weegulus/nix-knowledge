+++
name = "nix-release-determinate-3-11-2"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.11.2 -- * Based on upstream Nix 2.31.1."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-11-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.11.2 (2025-09-12)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.11.2.md`

# Release 3.11.2 (2025-09-12)

* Based on [upstream Nix 2.31.1](../release-notes/rl-2.31.md).

## What's Changed

### Fix some interactions with the registry and flakes that include a `?dir=` parameter

Some users were experiencing issues when their flake registry contained a flake that included a `?dir=` parameter, causing commands like `nix eval registry-with-flake-in-subdir#output` and those that used --inputs-from` to fail or behave incorrectly.

This is now fixed, so use your flakes inside subdirs without fear!

PRs: [DeterminateSystems/nix-src#196](https://github.com/DeterminateSystems/nix-src/pull/196), [DeterminateSystems/nix-src#199](https://github.com/DeterminateSystems/nix-src/pull/199)

### Only substitute inputs if they haven't already been fetched

When using `lazy-trees`, you might have noticed Nix fetching some source inputs from a cache, even though you could have sworn it already fetched those inputs!

This fixes that behavior such that Nix will try to fetch inputs from their original location, and only if that fails fall back to fetching from a substituter.

PR: [DeterminateSystems/nix-src#202](https://github.com/DeterminateSystems/nix-src/pull/202)


**Full Changelog**: [v3.11.1...v3.11.2](https://github.com/DeterminateSystems/nix-src/compare/v3.11.1...v3.11.2)
