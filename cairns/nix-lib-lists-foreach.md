+++
name = "nix-lib-lists-foreach"
description = "lib.lists.forEach -- Apply the function to each element in the list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-foreach", "lib-foreach"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.forEach

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:94` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.forEach`

noogle: https://noogle.dev/f/lib/lists/forEach/

Apply the function to each element in the list.
Same as `map`, but arguments flipped.

# Inputs

`xs`

: 1\. Function argument

`f`

: 2\. Function argument

# Type

```
forEach :: [a] -> (a -> b) -> [b]
```

# Examples
:::{.example}
## `lib.lists.forEach` usage example

```nix
forEach [ 1 2 ] (x:
  toString x
)
=> [ "1" "2" ]
```

:::
