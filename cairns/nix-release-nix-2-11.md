+++
name = "nix-release-nix-2-11"
description = "nix 2.35.6+jobserver (live) release notes 2.11 -- * `nix copy` now copies the store paths in parallel as much as possible (again)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2-11"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 2.11 (2022-08-24)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-2.11.md`

# Release 2.11 (2022-08-24)

* `nix copy` now copies the store paths in parallel as much as possible (again).
  This doesn't apply for the `daemon` and `ssh-ng` stores which copy everything
  in one batch to avoid latencies issues.
