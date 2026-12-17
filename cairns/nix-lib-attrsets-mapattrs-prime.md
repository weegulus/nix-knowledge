+++
name = "nix-lib-attrsets-mapattrs-prime"
description = "lib.attrsets.mapAttrs' -- Like `mapAttrs`, but allows the name of each attribute to be changed in addition to the value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-mapattrs-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.mapAttrs'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1045` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/attrsets/mapAttrs'/

Like `mapAttrs`, but allows the name of each attribute to be
changed in addition to the value.  The applied function should
return both the new name and value as a `nameValuePair`.

# Inputs

`f`

: A function, given an attribute's name and value, returns a new `nameValuePair`.

`set`

: Attribute set to map over.

# Type

```
mapAttrs' :: (String -> a -> { name :: String; value :: b; }) -> { [String] :: a } -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.mapAttrs'` usage example

```nix
mapAttrs' (name: value: nameValuePair ("foo_" + name) ("bar-" + value))
   { x = "a"; y = "b"; }
=> { foo_x = "bar-a"; foo_y = "bar-b"; }
```

:::
