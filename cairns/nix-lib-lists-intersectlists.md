+++
name = "nix-lib-lists-intersectlists"
description = "lib.lists.intersectLists -- Intersects list `list1` and another list (`list2`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-intersectlists", "lib-intersectlists"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.intersectLists

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2082` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.intersectLists`

noogle: https://noogle.dev/f/lib/lists/intersectLists/

Intersects list `list1` and another list (`list2`).

O(nm) complexity.

# Inputs

`list1`

: First list

`list2`

: Second list

# Type

```
intersectLists :: [a] -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.intersectLists` usage example

```nix
intersectLists [ 1 2 3 ] [ 6 3 2 ]
=> [ 3 2 ]
```

:::
