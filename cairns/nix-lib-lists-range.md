+++
name = "nix-lib-lists-range"
description = "lib.lists.range -- Returns a list of integers from `first` up to and including `last`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-range", "lib-range"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.range

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:901` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.range`

noogle: https://noogle.dev/f/lib/lists/range/

Returns a list of integers from `first` up to and including `last`.

# Inputs

`first`

: First integer in the range

`last`

: Last integer in the range

# Type

```
range :: Int -> Int -> [Int]
```

# Examples
:::{.example}
## `lib.lists.range` usage example

```nix
range 2 4
=> [ 2 3 4 ]
range 3 2
=> [ ]
```

:::
