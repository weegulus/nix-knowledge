+++
name = "nix-lib-attrsets-zipattrswith"
description = "lib.attrsets.zipAttrsWith -- Merge sets of attributes and use the function `f` to merge attribute values."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-zipattrswith", "builtins-zipattrswith", "lib-zipattrswith"]
related = ["nix-reference", "nix-builtin-zipattrswith"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.zipAttrsWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1546` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.zipAttrsWith`, `lib.zipAttrsWith`

noogle: https://noogle.dev/f/lib/attrsets/zipAttrsWith/

Merge sets of attributes and use the function `f` to merge attribute values.
Like `lib.attrsets.zipAttrsWithNames` with all key names are passed for `names`.

Implementation note: Common names appear multiple times in the list of
names, hopefully this does not affect the system because the maximal
laziness avoid computing twice the same expression and `listToAttrs` does
not care about duplicated attribute names.

# Type

```
zipAttrsWith :: (String -> [a] -> b) -> [{ [String] :: a }] -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.zipAttrsWith` usage example

```nix
zipAttrsWith (name: values: values) [{a = "x";} {a = "y"; b = "z";}]
=> { a = ["x" "y"]; b = ["z"]; }
```

:::
