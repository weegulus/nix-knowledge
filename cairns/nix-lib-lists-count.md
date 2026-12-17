+++
name = "nix-lib-lists-count"
description = "lib.lists.count -- Count how many elements of `list` match the supplied predicate function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-count", "lib-count"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.count

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:765` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.count`

noogle: https://noogle.dev/f/lib/lists/count/

Count how many elements of `list` match the supplied predicate
function.

# Inputs

`pred`

: Predicate

# Type

```
count :: (a -> Bool) -> [a] -> Int
```

# Examples
:::{.example}
## `lib.lists.count` usage example

```nix
count (x: x == 3) [ 3 2 3 4 6 ]
=> 2
```

:::
