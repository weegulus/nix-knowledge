+++
name = "nix-lib-lists-take"
description = "lib.lists.take -- Returns the first (at most) N elements of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-take", "lib-take"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.take

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1530` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.take`

noogle: https://noogle.dev/f/lib/lists/take/

Returns the first (at most) N elements of a list.

# Inputs

`count`

: Number of elements to take

`list`

: Input list

# Type

```
take :: Int -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.take` usage example

```nix
take 2 [ "a" "b" "c" "d" ]
=> [ "a" "b" ]
take 2 [ ]
=> [ ]
```

:::
