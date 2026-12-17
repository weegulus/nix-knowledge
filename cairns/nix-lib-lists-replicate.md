+++
name = "nix-lib-lists-replicate"
description = "lib.lists.replicate -- Returns a list with `n` copies of an element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-replicate", "lib-replicate"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.replicate

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:935` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.replicate`

noogle: https://noogle.dev/f/lib/lists/replicate/

Returns a list with `n` copies of an element.

# Inputs

`n`

: 1\. Function argument

`elem`

: 2\. Function argument

# Type

```
replicate :: Int -> a -> [a]
```

# Examples
:::{.example}
## `lib.lists.replicate` usage example

```nix
replicate 3 "a"
=> [ "a" "a" "a" ]
replicate 2 true
=> [ true true ]
```

:::
