+++
name = "nix-lib-attrsets-attrbypath"
description = "lib.attrsets.attrByPath -- Returns an attribute from nested attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-attrbypath", "lib-attrbypath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.attrByPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:88` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.attrByPath`

noogle: https://noogle.dev/f/lib/attrsets/attrByPath/

Returns an attribute from nested attribute sets.

Nix has an [attribute selection operator `.`](https://nixos.org/manual/nix/stable/language/operators#attribute-selection) which is sufficient for such queries, as long as the number of attributes is static. For example:

```nix
(x.a.b or 6) == attrByPath ["a" "b"] 6 x
# and
(x.${f p}."example.com" or 6) == attrByPath [ (f p) "example.com" ] 6 x
```

# Inputs

`attrPath`

: A list of strings representing the attribute path to return from `set`

`default`

: Default value if `attrPath` does not resolve to an existing value

`set`

: The nested attribute set to select values from

# Type

```
attrByPath :: [String] -> Any -> AttrSet -> Any
```

# Examples
:::{.example}
## `lib.attrsets.attrByPath` usage example

```nix
x = { a = { b = 3; }; }
# ["a" "b"] is equivalent to x.a.b
# 6 is a default value to return if the path does not exist in attrset
attrByPath ["a" "b"] 6 x
=> 3
attrByPath ["z" "z"] 6 x
=> 6
```

:::
