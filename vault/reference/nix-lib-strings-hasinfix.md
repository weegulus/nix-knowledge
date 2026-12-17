---
source: cairns/nix-lib-strings-hasinfix.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-hasinfix, lib-hasinfix]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.hasInfix -- Determine whether a string contains the given infix Inputs `infix` : 1\.

# lib.strings.hasInfix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:938` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.hasInfix`

noogle: https://noogle.dev/f/lib/strings/hasInfix/

Determine whether a string contains the given infix

# Inputs

`infix`
: 1\. Function argument

`content`
: 2\. Function argument

# Type

```
hasInfix :: String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.hasInfix` usage example

```nix
hasInfix "bc" "abcd"
=> true
hasInfix "ab" "abcd"
=> true
hasInfix "cd" "abcd"
=> true
hasInfix "foo" "abcd"
=> false
```

:::

## Related cairns

- [[nix-reference]]
