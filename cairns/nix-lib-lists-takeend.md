+++
name = "nix-lib-lists-takeend"
description = "lib.lists.takeEnd -- Returns the last (at most) N elements of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-takeend", "lib-takeend"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.takeEnd

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1569` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.takeEnd`

noogle: https://noogle.dev/f/lib/lists/takeEnd/

Returns the last (at most) N elements of a list.

# Inputs

`count`

: Maximum number of elements to pick

`list`

: Input list

# Type

```
takeEnd :: Int -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.takeEnd` usage example

```nix
takeEnd 2 [ "a" "b" "c" "d" ]
=> [ "c" "d" ]
takeEnd 2 [ ]
=> [ ]
```

:::
