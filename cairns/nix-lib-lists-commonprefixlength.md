+++
name = "nix-lib-lists-commonprefixlength"
description = "lib.lists.commonPrefixLength -- Returns the length of the common prefix of two lists, i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-commonprefixlength"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.commonPrefixLength

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1851` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/commonPrefixLength/

Returns the length of the common prefix of two lists,
i.e. the number of leading elements that are pairwise equal.

This is more efficient than `length (commonPrefix a b)` because
it avoids allocating an intermediate list.

# Type

```
commonPrefixLength :: [a] -> [a] -> Int
```

# Examples
:::{.example}
## `lib.lists.commonPrefixLength` usage example

```nix
commonPrefixLength [ 1 2 3 4 5 6 ] [ 1 2 4 8 ]
=> 2
commonPrefixLength [ 1 2 3 ] [ 1 2 3 4 5 ]
=> 3
commonPrefixLength [ 1 2 3 ] [ 4 5 6 ]
=> 0
```

:::
