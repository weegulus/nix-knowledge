+++
name = "nix-lib-attrsets-mapattrstolistrecursive"
description = "lib.attrsets.mapAttrsToListRecursive -- Apply a function to each leaf (non‐attribute‐set attribute) of a tree of nested attribute sets, returning the results of the function as a list, ordered lexicographically by their attribute paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrstolistrecursive", "lib-mapattrstolistrecursive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrsToListRecursive

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1231` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapAttrsToListRecursive`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrsToListRecursive/

Apply a function to each leaf (non‐attribute‐set attribute) of a tree of
nested attribute sets, returning the results of the function as a list,
ordered lexicographically by their attribute paths.

Like `mapAttrsRecursive`, but concatenates the mapping function results
into a list.

# Inputs

`f`

: Mapping function which, given an attribute’s path and value, returns a
  new value.

  This value will be an element of the list returned by
  `mapAttrsToListRecursive`.

  The first argument to the mapping function is a list of attribute names
  forming the path to the leaf attribute. The second argument is the leaf
  attribute value, which will never be an attribute set.

`set`

: Attribute set to map over.

# Type

```
mapAttrsToListRecursive :: ([String] -> a -> b) -> AttrSet -> [b]
```

# Examples
:::{.example}
## `lib.attrsets.mapAttrsToListRecursive` usage example

```nix
mapAttrsToListRecursive (path: value: "${concatStringsSep "." path}=${value}")
  { n = { a = "A"; m = { b = "B"; c = "C"; }; }; d = "D"; }
=> [ "n.a=A" "n.m.b=B" "n.m.c=C" "d=D" ]
```
:::
