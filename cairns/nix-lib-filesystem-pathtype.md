+++
name = "nix-lib-filesystem-pathtype"
description = "lib.filesystem.pathType -- The type of a path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-pathtype", "builtins-readfiletype", "lib-filesystem-readfiletype", "lib-pathtype", "lib-readfiletype"]
related = ["nix-reference", "nix-builtin-readfiletype"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.pathType

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:69` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.readFileType`, `lib.filesystem.readFileType`, `lib.pathType`, `lib.readFileType`

noogle: https://noogle.dev/f/lib/filesystem/pathType/

The type of a path. The path needs to exist and be accessible.
The result is either `"directory"` for a directory, `"regular"` for a
regular file, `"symlink"` for a symlink, or `"unknown"` for anything else.

# Inputs

path

: The path to query

# Type

```
pathType :: Path -> String
```

# Examples
:::{.example}
## `lib.filesystem.pathType` usage example

```nix
pathType /.
=> "directory"

pathType /some/file.nix
=> "regular"
```

:::
