+++
name = "nix-release-determinate-3-22-5"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.22.5 -- * Based on upstream Nix 2.35.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-22-5"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.22.5 (2026-09-17)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.22.5.md`

# Release 3.22.5 (2026-09-17)

* Based on [upstream Nix 2.35.2](../release-notes/rl-2.35.md).

## Performance improvements

* libutil/serialise: Use zero-copy copy_file_range for copying PosixFileSourceAccessor -> FdSink by @xokdvium in [DeterminateSystems/nix-src#630](https://github.com/DeterminateSystems/nix-src/pull/630)


**Full Changelog**: [v3.22.4...v3.22.5](https://github.com/DeterminateSystems/nix-src/compare/v3.22.4...v3.22.5)
