+++
name = "nix-lib-lists-mutuallyexclusive"
description = "lib.lists.mutuallyExclusive -- Test if two lists have no common element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-mutuallyexclusive", "lib-mutuallyexclusive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.mutuallyExclusive

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2138` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mutuallyExclusive`

noogle: https://noogle.dev/f/lib/lists/mutuallyExclusive/

Test if two lists have no common element.
It should be slightly more efficient than `intersectLists a b == []`.

# Inputs

`a`

: 1\. Function argument

`b`

: 2\. Function argument

# Type

```
mutuallyExclusive :: [a] -> [a] -> Bool
```
