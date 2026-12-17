+++
name = "nix-release-nix-2-5"
description = "nix 2.35.6+jobserver (live) release notes 2.5 -- * The garbage collector no longer blocks new builds, so the message `waiting for the big garbage collector lock...` is a thing of the past."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2-5"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 2.5 (2021-12-13)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-2.5.md`

# Release 2.5 (2021-12-13)

* The garbage collector no longer blocks new builds, so the message
  `waiting for the big garbage collector lock...` is a thing of the
  past.

* Binary cache stores now have a setting `compression-level`.

* `nix develop` now has a flag `--unpack` to run `unpackPhase`.

* Lists can now be compared lexicographically using the `<` operator.

* New built-in function: `builtins.groupBy`, with the same functionality as
  Nixpkgs' `lib.groupBy`, but faster.

* `nix repl` now has a `:log` command.
