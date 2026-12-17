+++
name = "nix-lib-lists-commonprefix"
description = "lib.lists.commonPrefix -- The common prefix of two lists."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-commonprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.commonPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1821` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/commonPrefix/

The common prefix of two lists.

# Inputs

`list1`

: 1\. Function argument

`list2`

: 2\. Function argument

# Type

```
commonPrefix :: [a] -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.commonPrefix` usage example

```nix
commonPrefix [ 1 2 3 4 5 6 ] [ 1 2 4 8 ]
=> [ 1 2 ]
commonPrefix [ 1 2 3 ] [ 1 2 3 4 5 ]
=> [ 1 2 3 ]
commonPrefix [ 1 2 3 ] [ 4 5 6 ]
=> [ ]
```

:::
