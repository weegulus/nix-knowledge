---
source: cairns/nixpkgs-man-stdenv-multiple-output-using-a-split-package.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-multiple-output-using-a-split-package

> nixpkgs manual, stdenv/multiple-output.chapter.md: Using a split package -- In the Nix language the individual outputs can be reached explicitly as attributes, e.g.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/multiple-output.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-multiple-outputs-using-split-packages

## Using a split package {#sec-multiple-outputs-using-split-packages}

In the Nix language the individual outputs can be reached explicitly as attributes, e.g. `coreutils.info`, but the typical case is just using packages as build inputs.

When a multiple-output derivation gets into a build input of another derivation, the `dev` output is added if it exists, otherwise the first output is added. In addition to that, `propagatedBuildOutputs` of that package which by default contain `$outputBin` and `$outputLib` are also added. (See [](#multiple-output-file-type-groups).)

In some cases it may be desirable to combine different outputs under a single store path. The `symlinkJoin` builder can be used to do this. (See [](#trivial-builder-symlinkJoin)). Note that this may negate some closure size benefits of using a multiple-output package.

## Related cairns

- [[nix-reference]]
