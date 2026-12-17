+++
name = "nix-release-nix-2-22"
description = "nix 2.35.6+jobserver (live) release notes 2.22 -- Significant changes - Remove experimental repl-flake #10103 #10299 The `repl-flake` experimental feature has been removed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2-22"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 2.22.0 (2024-04-23)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-2.22.md`

# Release 2.22.0 (2024-04-23)

### Significant changes

- Remove experimental repl-flake [#10103](https://github.com/NixOS/nix/issues/10103) [#10299](https://github.com/NixOS/nix/pull/10299)

  The `repl-flake` experimental feature has been removed. The `nix repl` command now works like the rest of the new CLI in that `nix repl {path}` now tries to load a flake at `{path}` (or fails if the `flakes` experimental feature isn't enabled).

### Other changes

- `nix eval` prints derivations as `.drv` paths [#10200](https://github.com/NixOS/nix/pull/10200)

  `nix eval` will now print derivations as their `.drv` paths, rather than as
  attribute sets. This makes commands like `nix eval nixpkgs#bash` terminate
  instead of infinitely looping into recursive self-referential attributes:

  ```ShellSession
  $ nix eval nixpkgs#bash
  «derivation /nix/store/m32cbgbd598f4w299g0hwyv7gbw6rqcg-bash-5.2p26.drv»
  ```
