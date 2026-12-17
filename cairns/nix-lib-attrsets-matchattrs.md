+++
name = "nix-lib-attrsets-matchattrs"
description = "lib.attrsets.matchAttrs -- Recurse into every attribute set of the first argument and check that: - Each attribute path also exists in the second argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-matchattrs", "lib-matchattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.matchAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1799` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.matchAttrs`

noogle: https://noogle.dev/f/lib/attrsets/matchAttrs/

Recurse into every attribute set of the first argument and check that:
- Each attribute path also exists in the second argument.
- If the attribute's value is not a nested attribute set, it must have the same value in the right argument.

# Inputs

`pattern`

: Attribute set structure to match

`attrs`

: Attribute set to check

# Type

```
matchAttrs :: AttrSet -> AttrSet -> Bool
```

# Examples
:::{.example}
## `lib.attrsets.matchAttrs` usage example

```nix
matchAttrs { cpu = {}; } { cpu = { bits = 64; }; }
=> true
```

:::
