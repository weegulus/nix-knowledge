+++
name = "nix-lib-attrsets-mergeattrslist"
description = "lib.attrsets.mergeAttrsList -- Merge a list of attribute sets together using the `//` operator."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mergeattrslist", "lib-mergeattrslist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mergeAttrsList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1604` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mergeAttrsList`

noogle: https://noogle.dev/f/lib/attrsets/mergeAttrsList/

Merge a list of attribute sets together using the `//` operator.
In case of duplicate attributes, values from later list elements take precedence over earlier ones.
The result is the same as `foldl mergeAttrs { }`, but the performance is better for large inputs.
For n list elements, each with an attribute set containing m unique attributes, the complexity of this operation is O(nm log n).

# Inputs

`list`

: 1\. Function argument

# Type

```
mergeAttrsList :: [AttrSet] -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.mergeAttrsList` usage example

```nix
mergeAttrsList [ { a = 0; b = 1; } { c = 2; d = 3; } ]
=> { a = 0; b = 1; c = 2; d = 3; }
mergeAttrsList [ { a = 0; } { a = 1; } ]
=> { a = 1; }
```

:::
