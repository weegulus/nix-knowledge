---
source: cairns/nix-lib-attrsets-getattrs.md
tags: [nix-ref-generated, nix-ref-lib, lib-attrsets-getattrs, lib-getattrs]
type: reference
status: active
verified: 2026-12-08
---

> lib.attrsets.getAttrs -- Given a set of attribute names, return the set of the corresponding attributes from the given set.

# lib.attrsets.getAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:591` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getAttrs`

noogle: https://noogle.dev/f/lib/attrsets/getAttrs/

Given a set of attribute names, return the set of the corresponding
attributes from the given set.

# Inputs

`names`

: A list of attribute names to get out of `set`

`set`

: The set to get the named attributes from

# Type

```
getAttrs :: [String] -> { [String] :: a } -> { [String] :: a }
```

# Examples
:::{.example}
## `lib.attrsets.getAttrs` usage example

```nix
getAttrs [ "a" "b" ] { a = 1; b = 2; c = 3; }
=> { a = 1; b = 2; }
```

:::

## Related cairns

- [[nix-reference]]
