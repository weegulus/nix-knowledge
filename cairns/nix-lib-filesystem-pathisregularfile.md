+++
name = "nix-lib-filesystem-pathisregularfile"
description = "lib.filesystem.pathIsRegularFile -- Whether a path exists and is a regular file, meaning not a symlink or any other special file type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-pathisregularfile", "lib-pathisregularfile"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.pathIsRegularFile

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:137` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.pathIsRegularFile`

noogle: https://noogle.dev/f/lib/filesystem/pathIsRegularFile/

Whether a path exists and is a regular file, meaning not a symlink or any other special file type.

# Inputs

`path`

: 1\. Function argument

# Type

```
pathIsRegularFile :: Path -> Bool
```

# Examples
:::{.example}
## `lib.filesystem.pathIsRegularFile` usage example

```nix
pathIsRegularFile /.
=> false

pathIsRegularFile /this/does/not/exist
=> false

pathIsRegularFile /some/file.nix
=> true
```

:::
