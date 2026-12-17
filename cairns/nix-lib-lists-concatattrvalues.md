+++
name = "nix-lib-lists-concatattrvalues"
description = "lib.lists.concatAttrValues -- Concatenate all attributes of an attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-concatattrvalues", "lib-concatattrvalues"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.concatAttrValues

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2167` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatAttrValues`

noogle: https://noogle.dev/f/lib/lists/concatAttrValues/

Concatenate all attributes of an attribute set.
This assumes that every attribute of the set is a list.

# Inputs

`set`

: Attribute set with attributes that are lists

# Type

```
concatAttrValues :: { [String] :: [a] } -> [a]
```

# Examples
:::{.example}
## `lib.concatAttrValues` usage example

```nix
concatAttrValues { a = [ 1 2 ]; b = [ 3 ]; }
=> [ 1 2 3 ]
```

:::
