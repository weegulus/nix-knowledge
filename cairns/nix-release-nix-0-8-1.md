+++
name = "nix-release-nix-0-8-1"
description = "nix 2.35.6+jobserver (live) release notes 0.8.1 -- This is a bug fix release."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-0-8-1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 0.8.1 (2005-04-13)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-0.8.1.md`

# Release 0.8.1 (2005-04-13)

This is a bug fix release.

  - Patch downloading was broken.

  - The garbage collector would not delete paths that had references
    from invalid (but substitutable) paths.
