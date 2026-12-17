---
source: cairns/nix-lib-strings-removesuffix.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-removesuffix, lib-removesuffix]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.removeSuffix -- Returns a string without the specified suffix, if the suffix matches.

# lib.strings.removeSuffix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1966` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.removeSuffix`

noogle: https://noogle.dev/f/lib/strings/removeSuffix/

Returns a string without the specified suffix, if the suffix matches.

# Inputs

`suffix`
: Suffix to remove if it matches

`str`
: Input string

# Type

```
removeSuffix :: String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.removeSuffix` usage example

```nix
removeSuffix "front" "homefront"
=> "home"
removeSuffix "xxx" "homefront"
=> "homefront"
```

:::

## Related cairns

- [[nix-reference]]
