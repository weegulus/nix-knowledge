+++
name = "nix-lib-filesystem-pathisdirectory"
description = "lib.filesystem.pathIsDirectory -- Whether a path exists and is a directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-pathisdirectory", "lib-pathisdirectory"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.pathIsDirectory

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:103` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.pathIsDirectory`

noogle: https://noogle.dev/f/lib/filesystem/pathIsDirectory/

Whether a path exists and is a directory.

# Inputs

`path`

: 1\. Function argument

# Type

```
pathIsDirectory :: Path -> Bool
```

# Examples
:::{.example}
## `lib.filesystem.pathIsDirectory` usage example

```nix
pathIsDirectory /.
=> true

pathIsDirectory /this/does/not/exist
=> false

pathIsDirectory /some/file.nix
=> false
```

:::
