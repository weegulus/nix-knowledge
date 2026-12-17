+++
name = "nix-lib-attrsets-mapattrstolist"
description = "lib.attrsets.mapAttrsToList -- Call a function for each attribute in the given set and return the result in a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrstolist", "lib-mapattrstolist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrsToList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1079` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapAttrsToList`

noogle: https://noogle.dev/f/lib/attrsets/mapAttrsToList/

Call a function for each attribute in the given set and return
the result in a list.

# Inputs

`f`

: A function, given an attribute's name and value, returns a new value.

`attrs`

: Attribute set to map over.

# Type

```
mapAttrsToList :: (String -> a -> b) -> { [String] :: a } -> [b]
```

# Examples
:::{.example}
## `lib.attrsets.mapAttrsToList` usage example

```nix
mapAttrsToList (name: value: name + value)
   { x = "a"; y = "b"; }
=> [ "xa" "yb" ]
```

:::
