---
source: cairns/nix-lib-attrsets-namevaluepair.md
tags: [nix-ref-generated, nix-ref-lib, lib-attrsets-namevaluepair, lib-namevaluepair]
type: reference
status: active
verified: 2026-12-08
---

> lib.attrsets.nameValuePair -- Utility function that creates a `{name, value}` pair as expected by `builtins.listToAttrs`.

# lib.attrsets.nameValuePair

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:977` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.nameValuePair`

noogle: https://noogle.dev/f/lib/attrsets/nameValuePair/

Utility function that creates a `{name, value}` pair as expected by `builtins.listToAttrs`.

# Inputs

`name`

: Attribute name

`value`

: Attribute value

# Type

```
nameValuePair :: String -> a -> { name :: String; value :: a; }
```

# Examples
:::{.example}
## `lib.attrsets.nameValuePair` usage example

```nix
nameValuePair "some" 6
=> { name = "some"; value = 6; }
```

:::

## Related cairns

- [[nix-reference]]
