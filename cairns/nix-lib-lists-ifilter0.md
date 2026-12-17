+++
name = "nix-lib-lists-ifilter0"
description = "lib.lists.ifilter0 -- Filter a list for elements that satisfy a predicate function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-ifilter0", "lib-ifilter0"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.ifilter0

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:387` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.ifilter0`

noogle: https://noogle.dev/f/lib/lists/ifilter0/

Filter a list for elements that satisfy a predicate function.
The predicate function is called with both the index and value for each element.
It must return `true`/`false` to include/exclude a given element in the result.
This function is strict in the result of the predicate function for each element.
This function has O(n) complexity.

Also see [`builtins.filter`](https://nixos.org/manual/nix/stable/language/builtins.html#builtins-filter) (available as `lib.lists.filter`),
which can be used instead when the index isn't needed.

# Inputs

`ipred`

: The predicate function, it takes two arguments:
  - 1. (int): the index of the element.
  - 2. (a): the value of the element.

  It must return `true`/`false` to include/exclude a given element from the result.

`list`

: The list to filter using the predicate.

# Type
```
ifilter0 :: (Int -> a -> Bool) -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.ifilter0` usage example

```nix
ifilter0 (i: v: i == 0 || v > 2) [ 1 2 3 ]
=> [ 1 3 ]
```
:::
