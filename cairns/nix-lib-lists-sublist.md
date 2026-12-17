+++
name = "nix-lib-lists-sublist"
description = "lib.lists.sublist -- Returns a list consisting of at most `count` elements of `list`, starting at index `start`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-sublist", "lib-sublist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.sublist

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1773` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.sublist`

noogle: https://noogle.dev/f/lib/lists/sublist/

Returns a list consisting of at most `count` elements of `list`,
starting at index `start`.

# Inputs

`start`

: Index at which to start the sublist

`count`

: Number of elements to take

`list`

: Input list

# Type

```
sublist :: Int -> Int -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.sublist` usage example

```nix
sublist 1 3 [ "a" "b" "c" "d" "e" ]
=> [ "b" "c" "d" ]
sublist 1 3 [ ]
=> [ ]
```

:::
