+++
name = "nix-lib-filesystem-listfilesrecursive"
description = "lib.filesystem.listFilesRecursive -- Given a directory, return a flattened list of all files within it recursively."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-listfilesrecursive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.listFilesRecursive

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:233` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/filesystem/listFilesRecursive/

Given a directory, return a flattened list of all files within it recursively.

# Inputs

`dir`

: The path to recursively list

# Type

```
listFilesRecursive :: Path -> [Path]
```
