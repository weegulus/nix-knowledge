+++
name = "nix-lib-fileset-union"
description = "lib.fileset.union -- The file set containing all files that are in either of two given file sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-union"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.union

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:555` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/union/

The file set containing all files that are in either of two given file sets.
This is the same as [`unions`](#function-library-lib.fileset.unions),
but takes just two file sets instead of a list.
See also [Union (set theory)](https://en.wikipedia.org/wiki/Union_(set_theory)).

The given file sets are evaluated as lazily as possible,
with the first argument being evaluated first if needed.

# Inputs

`fileset1`

: The first file set. This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

`fileset2`

: The second file set. This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

# Type

```
union :: FileSet -> FileSet -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.union` usage example

```nix
# Create a file set containing the file `Makefile`
# and all files recursively in the `src` directory
union ./Makefile ./src

# Create a file set containing the file `Makefile`
# and the LICENSE file from the parent directory
union ./Makefile ../LICENSE
```

:::
