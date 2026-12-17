+++
name = "nix-lib-lists-ziplists"
description = "lib.lists.zipLists -- Merges two lists of the same size together."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-ziplists", "lib-ziplists"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.zipLists

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1110` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.zipLists`

noogle: https://noogle.dev/f/lib/lists/zipLists/

Merges two lists of the same size together. If the sizes aren't the same
the merging stops at the shortest.

# Inputs

`fst`

: First list

`snd`

: Second list

# Type

```
zipLists :: [a] -> [b] -> [{ fst :: a; snd :: b; }]
```

# Examples
:::{.example}
## `lib.lists.zipLists` usage example

```nix
zipLists [ 1 2 ] [ "a" "b" ]
=> [ { fst = 1; snd = "a"; } { fst = 2; snd = "b"; } ]
```

:::
