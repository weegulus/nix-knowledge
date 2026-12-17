+++
name = "nix-lib-lists-concatmap"
description = "lib.lists.concatMap -- Map and concatenate the result."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-concatmap", "builtins-concatmap", "lib-concatmap", "lib-strings-concatmap"]
related = ["nix-reference", "nix-builtin-concatmap"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.concatMap

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:413` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.concatMap`, `lib.concatMap`, `lib.strings.concatMap`

noogle: https://noogle.dev/f/lib/lists/concatMap/

Map and concatenate the result.

# Type

```
concatMap :: (a -> [b]) -> [a] -> [b]
```

# Examples
:::{.example}
## `lib.lists.concatMap` usage example

```nix
concatMap (x: [x] ++ ["z"]) ["a" "b"]
=> [ "a" "z" "b" "z" ]
```

:::
