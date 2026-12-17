+++
name = "nix-lib-lists-ziplistswith"
description = "lib.lists.zipListsWith -- Merges two lists of the same size together."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-ziplistswith", "lib-ziplistswith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.zipListsWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1075` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.zipListsWith`

noogle: https://noogle.dev/f/lib/lists/zipListsWith/

Merges two lists of the same size together. If the sizes aren't the same
the merging stops at the shortest. How both lists are merged is defined
by the first argument.

# Inputs

`f`

: Function to zip elements of both lists

`fst`

: First list

`snd`

: Second list

# Type

```
zipListsWith :: (a -> b -> c) -> [a] -> [b] -> [c]
```

# Examples
:::{.example}
## `lib.lists.zipListsWith` usage example

```nix
zipListsWith (a: b: a + b) ["h" "l"] ["e" "o"]
=> ["he" "lo"]
```

:::
