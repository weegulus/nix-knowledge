+++
name = "nix-release-nix-0-9-2"
description = "nix 2.35.6+jobserver (live) release notes 0.9.2 -- This bug fix release fixes two problems on Mac OS X: - If Nix was linked against statically linked versions of the ATerm or Berkeley DB library, there would..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-0-9-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 0.9.2 (2005-09-21)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-0.9.2.md`

# Release 0.9.2 (2005-09-21)

This bug fix release fixes two problems on Mac OS X:

  - If Nix was linked against statically linked versions of the ATerm or
    Berkeley DB library, there would be dynamic link errors at runtime.

  - `nix-pull` and `nix-push` intermittently failed due to race
    conditions involving pipes and child processes with error messages
    such as `open2: open(GLOB(0x180b2e4), >&=9) failed: Bad
            file descriptor at /nix/bin/nix-pull line 77` (issue `NIX-14`).
