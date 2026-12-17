+++
name = "nix-lib-lists-drop"
description = "lib.lists.drop -- Remove the first (at most) N elements of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-drop", "lib-drop"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.drop

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1609` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.drop`

noogle: https://noogle.dev/f/lib/lists/drop/

Remove the first (at most) N elements of a list.

# Inputs

`count`

: Number of elements to drop

`list`

: Input list

# Type

```
drop :: Int -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.drop` usage example

```nix
drop 2 [ "a" "b" "c" "d" ]
=> [ "c" "d" ]
drop 2 [ ]
=> [ ]
```

:::
