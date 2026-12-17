+++
name = "nix-release-determinate-3-9-0"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.9.0 -- * Based on upstream Nix 2.30.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-9-0"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.9.0 (2025-08-26)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.9.0.md`

# Release 3.9.0 (2025-08-26)

* Based on [upstream Nix 2.30.2](../release-notes/rl-2.30.md).

## What's Changed

### Build-time flake inputs

Some of our users have hundreds or thousands of flake inputs.
In those cases, it is painfully slow for Nix to fetch all the inputs during evaluation of the flake.

Determinate Nix has an experimental feature for deferring the fetching to build time of the dependent derivations.

This is currently in developer preview.
If you would like to try it, add the experimental feature to your `/etc/nix/nix.custom.conf`:

```ini
extra-experimental-features = build-time-fetch-tree
```

Then, mark an input to be fetched at build time:

```nix
inputs.example = {
  type = "github";
  owner = "DeterminateSystems";
  repo = "example";
  flake = false; # <-- currently required
  buildTime = true;
};
```

Let us know what you think!

PR: [DeterminateSystems/nix-src#49](https://github.com/DeterminateSystems/nix-src/pull/49)

### Corrected inconsistent behavior of `nix flake check`

Users reported that `nix flake check` would not consistently validate the entire flake.

We've fixed this issue and improved our testing around `nix flake check`.

PR: [DeterminateSystems/nix-src#182](https://github.com/DeterminateSystems/nix-src/pull/182)

**Full Changelog**: [v3.8.6...v3.9.0](https://github.com/DeterminateSystems/nix-src/compare/v3.8.6...v3.9.0)
