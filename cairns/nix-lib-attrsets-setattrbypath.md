+++
name = "nix-lib-attrsets-setattrbypath"
description = "lib.attrsets.setAttrByPath -- Create a new attribute set with `value` set at the nested attribute location specified in `attrPath`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-setattrbypath", "lib-setattrbypath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.setAttrByPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:285` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.setAttrByPath`

noogle: https://noogle.dev/f/lib/attrsets/setAttrByPath/

Create a new attribute set with `value` set at the nested attribute location specified in `attrPath`.

# Inputs

`attrPath`

: A list of strings representing the attribute path to set

`value`

: The value to set at the location described by `attrPath`

# Type

```
setAttrByPath :: [String] -> Any -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.setAttrByPath` usage example

```nix
setAttrByPath ["a" "b"] 3
=> { a = { b = 3; }; }
```

:::
