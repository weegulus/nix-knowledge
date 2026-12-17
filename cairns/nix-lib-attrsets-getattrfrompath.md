+++
name = "nix-lib-attrsets-getattrfrompath"
description = "lib.attrsets.getAttrFromPath -- Like `attrByPath`, but without a default value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getattrfrompath", "lib-getattrfrompath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getAttrFromPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:335` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getAttrFromPath`

noogle: https://noogle.dev/f/lib/attrsets/getAttrFromPath/

Like `attrByPath`, but without a default value. If it doesn't find the
path it will throw an error.

Nix has an [attribute selection operator](https://nixos.org/manual/nix/stable/language/operators#attribute-selection) which is sufficient for such queries, as long as the number of attributes is static. For example:

```nix
x.a.b == getAttrFromPath ["a" "b"] x
# and
x.${f p}."example.com" == getAttrFromPath [ (f p) "example.com" ] x
```

# Inputs

`attrPath`

: A list of strings representing the attribute path to get from `set`

`set`

: The nested attribute set to find the value in.

# Type

```
getAttrFromPath :: [String] -> AttrSet -> Any
```

# Examples
:::{.example}
## `lib.attrsets.getAttrFromPath` usage example

```nix
x = { a = { b = 3; }; }
getAttrFromPath ["a" "b"] x
=> 3
getAttrFromPath ["z" "z"] x
=> error: cannot find attribute `z.z'
```

:::
