+++
name = "nix-lib-fileset-difference"
description = "lib.fileset.difference -- The file set containing all files from the first file set that are not in the second file set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-difference"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.difference

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:727` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/difference/

The file set containing all files from the first file set that are not in the second file set.
See also [Difference (set theory)](https://en.wikipedia.org/wiki/Complement_(set_theory)#Relative_complement).

The given file sets are evaluated as lazily as possible,
with the first argument being evaluated first if needed.

# Inputs

`positive`

: The positive file set. The result can only contain files that are also in this file set.  This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

`negative`

: The negative file set. The result will never contain files that are also in this file set.  This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

# Type

```
difference :: FileSet -> FileSet -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.difference` usage example

```nix
# Create a file set containing all files from the current directory,
# except ones under ./tests
difference ./. ./tests

let
  # A set of Nix-related files
  nixFiles = unions [ ./default.nix ./nix ./tests/default.nix ];
in
# Create a file set containing all files under ./tests, except ones in `nixFiles`,
# meaning only without ./tests/default.nix
difference ./tests nixFiles
```

:::
