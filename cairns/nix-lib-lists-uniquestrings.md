+++
name = "nix-lib-lists-uniquestrings"
description = "lib.lists.uniqueStrings -- Removes duplicate strings from the `list`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-uniquestrings", "lib-uniquestrings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.uniqueStrings

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2018` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.uniqueStrings`

noogle: https://noogle.dev/f/lib/lists/uniqueStrings/

Removes duplicate strings from the `list`. O(n log n) complexity.

:::{.note}
Order is not preserved.

All elements of the list must be strings without context.

This function fails when the list contains a non-string element or a [string with context](https://nix.dev/manual/nix/latest/language/string-context.html).
In that case use [`lib.lists.unique`](#function-library-lib.lists.unique) instead.
:::

# Inputs

`list`

: List of strings

# Type

```
uniqueStrings :: [String] -> [String]
```

# Examples
:::{.example}
## `lib.lists.uniqueStrings` usage example

```nix
uniqueStrings [ "foo" "bar" "foo" ]
=> [ "bar" "foo" ] # order is not preserved
```

:::
