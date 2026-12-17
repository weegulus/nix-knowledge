+++
name = "nix-lib-fileset-isfileset"
description = "lib.fileset.isFileset -- Tests whether a given value is a fileset, or can be used in place of a fileset."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-isfileset"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.isFileset

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:1051` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/isFileset/

Tests whether a given value is a fileset, or can be used in place of a fileset.

# Inputs

`value`

: The value to test

# Type

```
isFileset :: Any -> Bool
```

# Examples
:::{.example}
## `lib.fileset.isFileset` usage example

```nix
isFileset ./.
=> true

isFileset (unions [  ])
=> true

isFileset 1
=> false
```

:::
