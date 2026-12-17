+++
name = "nix-lib-attrsets-attrvals"
description = "lib.attrsets.attrVals -- Returns the specified attributes from a set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-attrvals", "lib-attrvals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.attrVals

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:535` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.attrVals`

noogle: https://noogle.dev/f/lib/attrsets/attrVals/

Returns the specified attributes from a set.

# Inputs

`nameList`

: The list of attributes to fetch from `set`. Each attribute name must exist on the attribute set

`set`

: The set to get attribute values from

# Type

```
attrVals :: [String] -> { [String] :: a } -> [a]
```

# Examples
:::{.example}
## `lib.attrsets.attrVals` usage example

```nix
attrVals ["a" "b" "c"] as
=> [as.a as.b as.c]
```

:::
