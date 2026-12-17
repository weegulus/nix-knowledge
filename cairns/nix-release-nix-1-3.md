+++
name = "nix-release-nix-1-3"
description = "nix 2.35.6+jobserver (live) release notes 1.3 -- This is primarily a bug fix release."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-1-3"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 1.3 (2013-01-04)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-1.3.md`

# Release 1.3 (2013-01-04)

This is primarily a bug fix release. When this version is first run on
Linux, it removes any immutable bits from the Nix store and increases
the schema version of the Nix store. (The previous release removed
support for setting the immutable bit; this release clears any remaining
immutable bits to make certain operations more efficient.)

This release has contributions from Eelco Dolstra and Stuart
Pernsteiner.
