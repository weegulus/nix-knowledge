+++
name = "nix-lib-filesystem-haskellpathsindir"
description = "lib.filesystem.haskellPathsInDir -- A map of all haskell packages defined in the given path, identified by having a cabal file with the same name as the directory itself."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-haskellpathsindir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.haskellPathsInDir

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:156` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/filesystem/haskellPathsInDir/

A map of all haskell packages defined in the given path,
identified by having a cabal file with the same name as the
directory itself.

# Inputs

`root`

: The directory within to search

# Type

```
haskellPathsInDir :: Path -> { [String] :: Path }
```
