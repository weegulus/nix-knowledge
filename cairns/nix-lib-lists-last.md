+++
name = "nix-lib-lists-last"
description = "lib.lists.last -- Returns the last element of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-last", "lib-last"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.last

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1891` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.last`

noogle: https://noogle.dev/f/lib/lists/last/

Returns the last element of a list.

This function throws an error if the list is empty.

# Inputs

`list`

: 1\. Function argument

# Type

```
last :: [a] -> a
```

# Examples
:::{.example}
## `lib.lists.last` usage example

```nix
last [ 1 2 3 ]
=> 3
```

:::
