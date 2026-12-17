+++
name = "nix-lib-attrsets-mapattrstolistrecursivecond"
description = "lib.attrsets.mapAttrsToListRecursiveCond -- Determine the nodes of a tree of nested attribute sets by applying a predicate, then apply a function to the leaves, returning the results as a list, ordered lexicographically by their attribute pa..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrstolistrecursivecond", "lib-mapattrstolistrecursivecond"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrsToListRecursiveCond

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1298` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapAttrsToListRecursiveCond`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrsToListRecursiveCond/

Determine the nodes of a tree of nested attribute sets by applying a
predicate, then apply a function to the leaves, returning the results
as a list, ordered lexicographically by their attribute paths.

Like `mapAttrsToListRecursive`, but takes an additional predicate to
decide whether to recurse into an attribute set.

Unlike `mapAttrsRecursiveCond` this predicate receives the attribute path
as its first argument, in addition to the attribute set.

# Inputs

`pred`

: Predicate to decide whether to recurse into an attribute set.

  If the predicate returns true, `mapAttrsToListRecursiveCond` recurses into
  the attribute set. If the predicate returns false, it does not recurse
  but instead applies the mapping function, treating the attribute set as
  a leaf.

  The first argument to the predicate is a list of attribute names forming
  the path to the attribute set. The second argument is the attribute set.

`f`

: Mapping function which, given an attribute’s path and value, returns a
  new value.

  This value will be an element of the list returned by
  `mapAttrsToListRecursiveCond`.

  The first argument to the mapping function is a list of attribute names
  forming the path to the leaf attribute. The second argument is the leaf
  attribute value, which may be an attribute set if the predicate returned
  false.

`set`

: Attribute set to map over.

# Type
```
mapAttrsToListRecursiveCond :: ([String] -> AttrSet -> Bool) -> ([String] -> a -> b) -> AttrSet -> [b]
```

# Examples
:::{.example}
## `lib.attrsets.mapAttrsToListRecursiveCond` usage example

```nix
mapAttrsToListRecursiveCond
  (path: as: !(lib.isDerivation as))
  (path: value: "--set=${lib.concatStringsSep "." path}=${toString value}")
  {
    rust.optimize = 2;
    target = {
      riscv64-unknown-linux-gnu.linker = pkgs.lld;
    };
  }
=> [ "--set=rust.optimize=2" "--set=target.riscv64-unknown-linux-gnu.linker=/nix/store/sjw4h1k…" ]
```
:::
