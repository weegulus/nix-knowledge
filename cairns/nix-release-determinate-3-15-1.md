+++
name = "nix-release-determinate-3-15-1"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.15.1 -- * Based on upstream Nix 2.33.0."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-15-1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.15.1 (2025-12-24)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.15.1.md`

# Release 3.15.1 (2025-12-24)

* Based on [upstream Nix 2.33.0](../release-notes/rl-2.33.md).

## What's Changed
Users reported the v3.15.0 tarball could not be fetched in a fixed-output derivation due to current stdenv paths present in the documentation. This release eliminated those paths.

PR: [DeterminateSystems/nix-src#306](https://github.com/DeterminateSystems/nix-src/pull/306)

Additionally, this change re-enables CodeRabbit's code review on our changes. CodeRabit was disabled by the upstream project, and we inadvertently included that change.

PR: [DeterminateSystems/nix-src#305](https://github.com/DeterminateSystems/nix-src/pull/305)


**Full Changelog**: [v3.15.0...v3.15.1](https://github.com/DeterminateSystems/nix-src/compare/v3.15.0...v3.15.1)
