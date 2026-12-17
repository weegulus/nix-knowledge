+++
name = "nix-lib-lists-reverselist"
description = "lib.lists.reverseList -- Reverse the order of the elements of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-reverselist", "lib-reverselist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.reverseList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1138` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.reverseList`

noogle: https://noogle.dev/f/lib/lists/reverseList/

Reverse the order of the elements of a list.

# Inputs

`xs`

: 1\. Function argument

# Type

```
reverseList :: [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.reverseList` usage example

```nix
reverseList [ "b" "o" "j" ]
=> [ "j" "o" "b" ]
```

:::
