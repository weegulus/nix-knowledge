+++
name = "nix-release-determinate-3-12-2"
description = "determinate 3.24.5-main.59ec5e4 release notes 3.12.2 -- * Based on upstream Nix 2.32.2."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-3-12-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 3.12.2 (2025-11-05)

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/release-notes-determinate/v3.12.2.md`

# Release 3.12.2 (2025-11-05)

* Based on [upstream Nix 2.32.2](../release-notes/rl-2.32.md).

## What's Changed

### Faster `revCount` computation

When using Git repositories with a long history, calculating the `revCount` attribute can take a long time. Determinate Nix now computes `revCount` using multiple threads, making it much faster.

Note that if you don't need `revCount`, you can disable it altogether by setting the flake input attribute `shallow = true`.

PR: [DeterminateSystems/nix-src#245](https://github.com/DeterminateSystems/nix-src/pull/245)

### More readable error messages

Previously, Nix showed full flakerefs in error messages such as stack traces, e.g.
```
   … from call site
     at «github:NixOS/nixpkgs/3bea86e918d8b54aa49780505d2d4cd9261413be?narHash=sha256-Ica%2B%2BSXFuLyxX9Q7YxhfZulUif6/gwM8AEQYlUxqSgE%3D»/lib/customisation.nix:69:16:
       68|     let
       69|       result = f origArgs;
         |                ^
       70|
```
It now abbreviates these by leaving out `narHash` and shortening Git revisions:
```
   … from call site
     at «github:NixOS/nixpkgs/3bea86e»/lib/customisation.nix:69:16:
       68|     let
       69|       result = f origArgs;
         |                ^
       70|
```

PR: [DeterminateSystems/nix-src#243](https://github.com/DeterminateSystems/nix-src/pull/243)

### Other changes

This release fixes an assertion failure in `nix flake check`. PR: [DeterminateSystems/nix-src#252](https://github.com/DeterminateSystems/nix-src/pull/252)

**Full Changelog**: [v3.12.1...v3.12.2](https://github.com/DeterminateSystems/nix-src/compare/v3.12.1...v3.12.2)
