+++
name = "nix-lib-lists-unique"
description = "lib.lists.unique -- Remove duplicate elements from the `list`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-unique", "lib-unique"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.unique

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1981` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.unique`

noogle: https://noogle.dev/f/lib/lists/unique/

Remove duplicate elements from the `list`. O(n^2) complexity.

:::{.note}
If the list only contains strings and order is not important, the complexity can be reduced to O(n log n) by using [`lib.lists.uniqueStrings`](#function-library-lib.lists.uniqueStrings) instead.
:::

# Inputs

`list`

: Input list

# Type

```
unique :: [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.unique` usage example

```nix
unique [ 3 2 3 4 ]
=> [ 3 2 4 ]
```

:::
