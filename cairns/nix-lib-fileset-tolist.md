+++
name = "nix-lib-fileset-tolist"
description = "lib.fileset.toList -- The list of file paths contained in the given file set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-tolist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.toList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:512` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/toList/

The list of file paths contained in the given file set.

:::{.note}
This function is strict in the entire file set.
This is in contrast with combinators [`lib.fileset.union`](#function-library-lib.fileset.union),
[`lib.fileset.intersection`](#function-library-lib.fileset.intersection) and [`lib.fileset.difference`](#function-library-lib.fileset.difference).

Thus it is recommended to call `toList` on file sets created using the combinators,
instead of doing list processing on the result of `toList`.
:::

The resulting list of files can be turned back into a file set using [`lib.fileset.unions`](#function-library-lib.fileset.unions).

# Inputs

`fileset`

: The file set whose file paths to return. This argument can also be a path, which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

# Type

```
toList :: FileSet -> [ Path ]
```

# Examples
:::{.example}
## `lib.fileset.toList` usage example

```nix
toList ./.
[ ./README.md ./Makefile ./src/main.c ./src/main.h ]

toList (difference ./. ./src)
[ ./README.md ./Makefile ]
```

:::
