---
source: cairns/nix-lib-lists-subtractlists.md
tags: [nix-ref-generated, nix-ref-lib, lib-lists-subtractlists, lib-subtractlists]
type: reference
status: active
verified: 2026-12-08
---

> lib.lists.subtractLists -- Subtracts list `e` from another list (`list2`).

# lib.lists.subtractLists

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2116` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.subtractLists`

noogle: https://noogle.dev/f/lib/lists/subtractLists/

Subtracts list `e` from another list (`list2`).

O(nm) complexity.

# Inputs

`e`

: First list

`list2`

: Second list

# Type

```
subtractLists :: [a] -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.subtractLists` usage example

```nix
subtractLists [ 3 2 ] [ 1 2 3 4 5 3 ]
=> [ 1 4 5 ]
```

:::

## Related cairns

- [[nix-reference]]
