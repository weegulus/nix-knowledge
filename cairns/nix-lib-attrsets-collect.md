+++
name = "nix-lib-attrsets-collect"
description = "lib.attrsets.collect -- Recursively collect sets that verify a given predicate named `pred` from the set `attrs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-collect", "lib-collect"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.collect

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:860` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.collect`

noogle: https://noogle.dev/f/lib/attrsets/collect/

Recursively collect sets that verify a given predicate named `pred`
from the set `attrs`. The recursion is stopped when the predicate is
verified.

# Inputs

`pred`

: Given an attribute's value, determine if recursion should stop.

`attrs`

: The attribute set to recursively collect.

# Type

```
collect :: (AttrSet -> Bool) -> AttrSet -> [Any]
```

# Examples
:::{.example}
## `lib.attrsets.collect` usage example

```nix
collect isList { a = { b = ["b"]; }; c = [1]; }
=> [["b"] [1]]

collect (x: x ? outPath)
   { a = { outPath = "a/"; }; b = { outPath = "b/"; }; }
=> [{ outPath = "a/"; } { outPath = "b/"; }]
```

:::
