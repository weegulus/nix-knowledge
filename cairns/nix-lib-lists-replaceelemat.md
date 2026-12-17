+++
name = "nix-lib-lists-replaceelemat"
description = "lib.lists.replaceElemAt -- Replaces a list's nth element with a new element Inputs `list` : Input list `idx` : index to replace `newElem` : new element to replace with Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-replaceelemat", "lib-replaceelemat"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.replaceElemAt

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2200` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.replaceElemAt`

noogle: https://noogle.dev/f/lib/lists/replaceElemAt/

Replaces a list's nth element with a new element

# Inputs

`list`
: Input list

`idx`
: index to replace

`newElem`
: new element to replace with

# Type

```
replaceElemAt :: [a] -> Int -> a -> [a]
```

# Examples
:::{.example}
## `replaceElemAt` usage example

```nix
lib.replaceElemAt` [1 2 3] 0 "a"
=> ["a" 2 3]
```

:::
