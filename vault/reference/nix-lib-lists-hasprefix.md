---
source: cairns/nix-lib-lists-hasprefix.md
tags: [nix-ref-generated, nix-ref-lib, lib-lists-hasprefix]
type: reference
status: active
verified: 2026-12-08
---

> lib.lists.hasPrefix -- Whether the first list is a prefix of the second list.

# lib.lists.hasPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1694` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/hasPrefix/

Whether the first list is a prefix of the second list.

# Inputs

`list1`

: 1\. Function argument

`list2`

: 2\. Function argument

# Type

```
hasPrefix :: [a] -> [a] -> Bool
```

# Examples
:::{.example}
## `lib.lists.hasPrefix` usage example

```nix
hasPrefix [ 1 2 ] [ 1 2 3 4 ]
=> true
hasPrefix [ 0 1 ] [ 1 2 3 4 ]
=> false
```

:::

## Related cairns

- [[nix-reference]]
