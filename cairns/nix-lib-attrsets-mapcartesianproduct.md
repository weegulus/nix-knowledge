+++
name = "nix-lib-attrsets-mapcartesianproduct"
description = "lib.attrsets.mapCartesianProduct -- Return the result of function `f` applied to the cartesian product of attribute set value combinations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapcartesianproduct", "lib-mapcartesianproduct"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapCartesianProduct

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:945` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapCartesianProduct`

noogle: https://noogle.dev/f/lib/attrsets/mapCartesianProduct/

Return the result of function `f` applied to the cartesian product of attribute set value combinations.
Equivalent to using `cartesianProduct` followed by `map`.

# Inputs

`f`

: A function, given an attribute set, it returns a new value.

`attrsOfLists`

: Attribute set with attributes that are lists of values

# Type

```
mapCartesianProduct :: ({ [String] :: a } -> b) -> { [String] :: a } -> [b]
```

# Examples
:::{.example}
## `lib.attrsets.mapCartesianProduct` usage example

```nix
mapCartesianProduct ({a, b}: "${a}-${b}") { a = [ "1" "2" ]; b = [ "3" "4" ]; }
=> [ "1-3" "1-4" "2-3" "2-4" ]
```

:::
