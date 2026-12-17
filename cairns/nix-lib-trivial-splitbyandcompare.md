+++
name = "nix-lib-trivial-splitbyandcompare"
description = "lib.trivial.splitByAndCompare -- Split type into two subtypes by predicate `p`, take all elements of the first subtype to be less than all the elements of the second subtype, compare elements of a single subtype with `yes` and `no..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-splitbyandcompare", "lib-splitbyandcompare"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.splitByAndCompare

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:738` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.splitByAndCompare`

noogle: https://noogle.dev/f/lib/trivial/splitByAndCompare/

Split type into two subtypes by predicate `p`, take all elements
of the first subtype to be less than all the elements of the
second subtype, compare elements of a single subtype with `yes`
and `no` respectively.

# Inputs

`p`

: Predicate

`yes`

: Comparison function if predicate holds for both values

`no`

: Comparison function if predicate holds for neither value

`a`

: First value to compare

`b`

: Second value to compare

# Type

```
splitByAndCompare :: (a -> Bool) -> (a -> a -> Int) -> (a -> a -> Int) -> (a -> a -> Int)
```

# Examples
:::{.example}
## `lib.trivial.splitByAndCompare` usage example

```nix
let cmp = splitByAndCompare (hasPrefix "foo") compare compare; in

cmp "a" "z" => -1
cmp "fooa" "fooz" => -1

cmp "f" "a" => 1
cmp "fooa" "a" => -1
# while
compare "fooa" "a" => 1
```

:::
