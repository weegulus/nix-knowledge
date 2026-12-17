+++
name = "nix-lib-attrsets-zipattrswithnames"
description = "lib.attrsets.zipAttrsWithNames -- Merge sets of attributes and use the function `f` to merge attributes values."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-zipattrswithnames", "lib-zipattrswithnames"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.zipAttrsWithNames

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1516` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.zipAttrsWithNames`

noogle: https://noogle.dev/f/lib/attrsets/zipAttrsWithNames/

Merge sets of attributes and use the function `f` to merge attributes
values.

# Inputs

`names`

: List of attribute names to zip.

`f`

: A function, accepts an attribute name, all the values, and returns a combined value.

`sets`

: List of values from the list of attribute sets.

# Type

```
zipAttrsWithNames :: [String] -> (String -> [a] -> b) -> [{ [String] :: a }] -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.zipAttrsWithNames` usage example

```nix
zipAttrsWithNames ["a"] (name: vs: vs) [{a = "x";} {a = "y"; b = "z";}]
=> { a = ["x" "y"]; }
```

:::
