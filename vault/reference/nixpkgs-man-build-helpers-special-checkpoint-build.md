---
source: cairns/nixpkgs-man-build-helpers-special-checkpoint-build.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-checkpoint-build

> nixpkgs manual, build-helpers/special/checkpoint-build.section.md: pkgs.checkpointBuildTools -- `pkgs.checkpointBuildTools` provides a way to build derivations incrementally.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/checkpoint-build.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-checkpoint-build

# pkgs.checkpointBuildTools  {#sec-checkpoint-build}

`pkgs.checkpointBuildTools` provides a way to build derivations incrementally. It consists of two functions to make checkpoint builds using Nix possible.

For hermeticity, Nix derivations do not allow any state to be carried over between builds, making a transparent incremental build within a derivation impossible.

However, we can tell Nix explicitly what the previous build state was, by representing that previous state as a derivation output. This allows the passed build state to be used for an incremental build.

To change a normal derivation to a checkpoint-based build, these steps must be taken:
  ```nix
  {
    checkpointArtifacts = (pkgs.checkpointBuildTools.prepareCheckpointBuild pkgs.virtualbox);
  }
  ```
  ```nix
  {
    changedVBox = pkgs.virtualbox.overrideAttrs (old: {
      src = path/to/vbox/sources;
    });
  }
  ```
  - use `mkCheckpointBuild changedVBox checkpointArtifacts`
  - enjoy shorter build times

## Related cairns

- [[nix-reference]]
