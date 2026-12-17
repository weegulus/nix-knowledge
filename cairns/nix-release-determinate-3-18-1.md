+++
name = "nix-release-determinate-3-18-1"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.18.1 -- * Based on upstream Nix 2.33.4."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-18-1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.18.1 (2026-04-23)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.18.1.md`

# Release 3.18.1 (2026-04-23)

* Based on [upstream Nix 2.33.4](../release-notes/rl-2.33.md).

## What's Changed

### Sentry integration improvements

This release includes fixes for a couple of issues with the Sentry integration:

* Ensures the chroot helper starts before the Sentry thread, allowing chroot stores to work again
* Resets Mach exception ports on macOS, so that exec'd programs do not communicate with Determinate Nix's `crashpad_handler`

Additionally, Determinate Nix now includes the Nix command and subcommand to Sentry reports to make it easier to discern where an issue happened.
Not that this does _not_ include any command-line arguments other than the command (such as `nix-daemon` and `nix`) and subcommand (such as `flake show`).

PRs:
* [DeterminateSystems/nix-src#433](https://github.com/DeterminateSystems/nix-src/pull/433)
* [DeterminateSystems/nix-src#432](https://github.com/DeterminateSystems/nix-src/pull/432)
* [DeterminateSystems/nix-src#436](https://github.com/DeterminateSystems/nix-src/pull/436)


**Full Changelog**: [v3.18.0...v3.18.1](https://github.com/DeterminateSystems/nix-src/compare/v3.18.0...v3.18.1)
