+++
name = "nix-lib-sources-sourcefilesbysuffices"
description = "lib.sources.sourceFilesBySuffices -- Get all files ending with the specified suffices from the given source directory or its descendants, omitting files that do not match any suffix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-sourcefilesbysuffices", "lib-sourcefilesbysuffices"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.sourceFilesBySuffices

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:288` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.sourceFilesBySuffices`

noogle: https://noogle.dev/f/lib/sources/sourceFilesBySuffices/

Get all files ending with the specified suffices from the given
source directory or its descendants, omitting files that do not match
any suffix. The result of the example below will include files like
`./dir/module.c` and `./dir/subdir/doc.xml` if present.

# Inputs

`src`

: Path or source containing the files to be returned

`exts`

: A list of file suffix strings

# Type

```
sourceFilesBySuffices :: SourceLike -> [String] -> Source
```

# Examples
:::{.example}
## `sourceFilesBySuffices` usage example

```nix
sourceFilesBySuffices ./. [ ".xml" ".c" ]
```

:::
