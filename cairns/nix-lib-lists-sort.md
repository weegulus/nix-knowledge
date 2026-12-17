+++
name = "nix-lib-lists-sort"
description = "lib.lists.sort -- Sort a list based on a comparator function which compares two elements and returns true if the first argument is strictly below the second argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-sort", "builtins-sort", "lib-sort"]
related = ["nix-reference", "nix-builtin-sort"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.sort

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1328` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.sort`, `lib.sort`

noogle: https://noogle.dev/f/lib/lists/sort/

Sort a list based on a comparator function which compares two
elements and returns true if the first argument is strictly below
the second argument.  The returned list is sorted in an increasing
order.  The implementation does a quick-sort.

See also [`sortOn`](#function-library-lib.lists.sortOn), which applies the
default comparison on a function-derived property, and may be more efficient.

# Inputs

`comparator`

: 1\. Function argument

`list`

: 2\. Function argument

# Type

```
sort :: (a -> a -> Bool) -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.sort` usage example

```nix
sort (p: q: p < q) [ 5 3 7 ]
=> [ 3 5 7 ]
```

:::
