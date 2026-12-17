+++
name = "nix-lib-attrsets-mapattrsrecursivecond"
description = "lib.attrsets.mapAttrsRecursiveCond -- Like `mapAttrsRecursive`, but it takes an additional predicate that tells it whether to recurse into an attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrsrecursivecond", "lib-mapattrsrecursivecond"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrsRecursiveCond

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1176` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapAttrsRecursiveCond`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrsRecursiveCond/

Like `mapAttrsRecursive`, but it takes an additional predicate that tells it whether to recurse into an attribute set.
If the predicate returns false, `mapAttrsRecursiveCond` does not recurse, but instead applies the mapping function.
If the predicate returns true, it does recurse, and does not apply the mapping function.

::: {.example #map-attrs-recursive-cond-example}
# Map over an leaf attributes defined by a condition

Map derivations to their `name` attribute.
Derivatons are identified as attribute sets that contain `{ type = "derivation"; }`.
```nix
mapAttrsRecursiveCond
  (as: !(as ? "type" && as.type == "derivation"))
  (path: x: x.name)
  attrs
```
:::

# Type
```
mapAttrsRecursiveCond :: (AttrSet -> Bool) -> ([String] -> a -> b) -> AttrSet -> AttrSet
```
