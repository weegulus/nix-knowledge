+++
name = "nix-lib-attrsets-cartesianproduct"
description = "lib.attrsets.cartesianProduct -- Return the cartesian product of attribute set value combinations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-cartesianproduct", "lib-cartesianproduct"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.cartesianProduct

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:905` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cartesianProduct`

noogle: https://noogle.dev/f/lib/attrsets/cartesianProduct/

Return the cartesian product of attribute set value combinations.

# Inputs

`attrsOfLists`

: Attribute set with attributes that are lists of values

# Type

```
cartesianProduct :: { [String] :: [a] } -> [{ [String] :: a }]
```

# Examples
:::{.example}
## `lib.attrsets.cartesianProduct` usage example

```nix
cartesianProduct { a = [ 1 2 ]; b = [ 10 20 ]; }
=> [
     { a = 1; b = 10; }
     { a = 1; b = 20; }
     { a = 2; b = 10; }
     { a = 2; b = 20; }
   ]
```

:::
