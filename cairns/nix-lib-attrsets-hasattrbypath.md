+++
name = "nix-lib-attrsets-hasattrbypath"
description = "lib.attrsets.hasAttrByPath -- Returns if an attribute from nested attribute set exists."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-hasattrbypath", "lib-hasattrbypath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.hasAttrByPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:156` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.hasAttrByPath`

noogle: https://noogle.dev/f/lib/attrsets/hasAttrByPath/

Returns if an attribute from nested attribute set exists.

Nix has a [has attribute operator `?`](https://nixos.org/manual/nix/stable/language/operators#has-attribute), which is sufficient for such queries, as long as the number of attributes is static. For example:

```nix
(x?a.b) == hasAttrByPath ["a" "b"] x
# and
(x?${f p}."example.com") == hasAttrByPath [ (f p) "example.com" ] x
```

**Laws**:
 1.  ```nix
     hasAttrByPath [] x == true
     ```

# Inputs

`attrPath`

: A list of strings representing the attribute path to check from `set`

`set`

: The nested attribute set to check

# Type

```
hasAttrByPath :: [String] -> AttrSet -> Bool
```

# Examples
:::{.example}
## `lib.attrsets.hasAttrByPath` usage example

```nix
x = { a = { b = 3; }; }
hasAttrByPath ["a" "b"] x
=> true
hasAttrByPath ["z" "z"] x
=> false
hasAttrByPath [] (throw "no need")
=> true
```

:::
