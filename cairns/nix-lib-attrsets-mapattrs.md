+++
name = "nix-lib-attrsets-mapattrs"
description = "lib.attrsets.mapAttrs -- Apply a function to each element in an attribute set, creating a new attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrs", "builtins-mapattrs", "lib-mapattrs"]
related = ["nix-reference", "nix-builtin-mapattrs"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1010` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.mapAttrs`, `lib.mapAttrs`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrs/

Apply a function to each element in an attribute set, creating a new attribute set.

# Inputs

`f`

: A function that takes an attribute name and its value, and returns the new value for the attribute.

`attrset`

: The attribute set to iterate through.

# Type

```
mapAttrs :: (String -> a -> b) -> { [String] :: a } -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.mapAttrs` usage example

```nix
mapAttrs (name: value: name + "-" + value)
   { x = "foo"; y = "bar"; }
=> { x = "x-foo"; y = "y-bar"; }
```

:::
