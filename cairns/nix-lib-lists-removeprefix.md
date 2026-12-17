+++
name = "nix-lib-lists-removeprefix"
description = "lib.lists.removePrefix -- Remove the first list as a prefix from the second list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-removeprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.removePrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1729` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/removePrefix/

Remove the first list as a prefix from the second list.
Error if the first list isn't a prefix of the second list.

# Inputs

`list1`

: 1\. Function argument

`list2`

: 2\. Function argument

# Type

```
removePrefix :: [a] -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.removePrefix` usage example

```nix
removePrefix [ 1 2 ] [ 1 2 3 4 ]
=> [ 3 4 ]
removePrefix [ 0 1 ] [ 1 2 3 4 ]
=> <error>
```

:::
