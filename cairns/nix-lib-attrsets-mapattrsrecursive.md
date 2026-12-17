+++
name = "nix-lib-attrsets-mapattrsrecursive"
description = "lib.attrsets.mapAttrsRecursive -- Like `mapAttrs`, except that it recursively applies itself to the *leaf* attributes of a potentially-nested attribute set: the second argument of the function will never be an attrset."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrsrecursive", "lib-mapattrsrecursive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrsRecursive

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1151` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapAttrsRecursive`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrsRecursive/

Like `mapAttrs`, except that it recursively applies itself to the *leaf* attributes of a potentially-nested attribute set:
the second argument of the function will never be an attrset.
Also, the first argument of the mapping function is a *list* of the attribute names that form the path to the leaf attribute.

For a function that gives you control over what counts as a leaf, see `mapAttrsRecursiveCond`.

::: {.example #map-attrs-recursive-example}
# Map over leaf attributes

```nix
mapAttrsRecursive (path: value: concatStringsSep "-" (path ++ [value]))
  { n = { a = "A"; m = { b = "B"; c = "C"; }; }; d = "D"; }
```
evaluates to
```nix
{ n = { a = "n-a-A"; m = { b = "n-m-b-B"; c = "n-m-c-C"; }; }; d = "d-D"; }
```
:::

# Type
```
mapAttrsRecursive :: ([String] -> a -> b) -> AttrSet -> AttrSet
```
