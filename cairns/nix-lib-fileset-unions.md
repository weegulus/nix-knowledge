+++
name = "nix-lib-fileset-unions"
description = "lib.fileset.unions -- The file set containing all files that are in any of the given file sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-unions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.unions

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:617` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/unions/

The file set containing all files that are in any of the given file sets.
This is the same as [`union`](#function-library-lib.fileset.unions),
but takes a list of file sets instead of just two.
See also [Union (set theory)](https://en.wikipedia.org/wiki/Union_(set_theory)).

The given file sets are evaluated as lazily as possible,
with earlier elements being evaluated first if needed.

# Inputs

`filesets`

: A list of file sets. The elements can also be paths, which get [implicitly coerced to file sets](#sec-fileset-path-coercion).

# Type

```
unions :: [ FileSet ] -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.unions` usage example

```nix
# Create a file set containing selected files
unions [
  # Include the single file `Makefile` in the current directory
  # This errors if the file doesn't exist
  ./Makefile

  # Recursively include all files in the `src/code` directory
  # If this directory is empty this has no effect
  ./src/code

  # Include the files `run.sh` and `unit.c` from the `tests` directory
  ./tests/run.sh
  ./tests/unit.c

  # Include the `LICENSE` file from the parent directory
  ../LICENSE
]
```

:::
