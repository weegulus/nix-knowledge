+++
name = "nix-lib-lists-remove"
description = "lib.lists.remove -- Remove elements equal to `e` from a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-remove", "lib-remove"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.remove

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:476` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.remove`

noogle: https://noogle.dev/f/lib/lists/remove/

Remove elements equal to `e` from a list.  Useful for `buildInputs`.

# Inputs

`e`

: Element to remove from `list`

`list`

: The list

# Type

```
remove :: a -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.remove` usage example

```nix
remove 3 [ 1 3 4 3 ]
=> [ 1 4 ]
```

:::
