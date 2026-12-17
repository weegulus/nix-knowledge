+++
name = "nix-lib-lists-dropend"
description = "lib.lists.dropEnd -- Remove the last (at most) N elements of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-dropend", "lib-dropend"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.dropEnd

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1648` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.dropEnd`

noogle: https://noogle.dev/f/lib/lists/dropEnd/

Remove the last (at most) N elements of a list.

# Inputs

`count`

: Number of elements to drop

`list`

: Input list

# Type

```
dropEnd :: Int -> [a] -> [a]
```

# Examples

:::{.example}
## `lib.lists.dropEnd` usage example

```nix
  dropEnd 2 [ "a" "b" "c" "d" ]
  => [ "a" "b" ]
  dropEnd 2 [ ]
  => [ ]
```
:::
