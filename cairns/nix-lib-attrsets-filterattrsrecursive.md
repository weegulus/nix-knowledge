+++
name = "nix-lib-attrsets-filterattrsrecursive"
description = "lib.attrsets.filterAttrsRecursive -- Filter an attribute set recursively by removing all attributes for which the given predicate return false."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-filterattrsrecursive", "lib-filterattrsrecursive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.filterAttrsRecursive

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:700` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.filterAttrsRecursive`

noogle: https://noogle.dev/f/lib/attrsets/filterAttrsRecursive/

Filter an attribute set recursively by removing all attributes for
which the given predicate return false.

# Inputs

`pred`

: Predicate taking an attribute name and an attribute value, which returns `true` to include the attribute, or `false` to exclude the attribute.

`set`

: The attribute set to filter

# Type

```
filterAttrsRecursive :: (String -> Any -> Bool) -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.filterAttrsRecursive` usage example

```nix
filterAttrsRecursive (n: v: v != null) { foo = { bar = null; }; }
=> { foo = {}; }
```

:::
