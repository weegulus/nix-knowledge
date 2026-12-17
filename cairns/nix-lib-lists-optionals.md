+++
name = "nix-lib-lists-optionals"
description = "lib.lists.optionals -- Returns a list or an empty list, depending on a boolean value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-optionals", "lib-optionals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.optionals

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:835` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.optionals`

noogle: https://noogle.dev/f/lib/lists/optionals/

Returns a list or an empty list, depending on a boolean value.

# Inputs

`cond`

: Condition

`elems`

: List to return if condition is true

# Type

```
optionals :: Bool -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.optionals` usage example

```nix
optionals true [ 2 3 ]
=> [ 2 3 ]
optionals false [ 2 3 ]
=> [ ]
```

:::
