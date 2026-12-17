+++
name = "nix-lib-fileset-intersection"
description = "lib.fileset.intersection -- The file set containing all files that are in both of two given file sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-intersection"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.intersection

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:668` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/intersection/

The file set containing all files that are in both of two given file sets.
See also [Intersection (set theory)](https://en.wikipedia.org/wiki/Intersection_(set_theory)).

The given file sets are evaluated as lazily as possible,
with the first argument being evaluated first if needed.

# Inputs

`fileset1`

: The first file set. This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

`fileset2`

: The second file set. This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

# Type

```
intersection :: FileSet -> FileSet -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.intersection` usage example

```nix
# Limit the selected files to the ones in ./., so only ./src and ./Makefile
intersection ./. (unions [ ../LICENSE ./src ./Makefile ])
```

:::
