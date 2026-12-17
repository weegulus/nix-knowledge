---
source: cairns/nix-lib-lists-all.md
tags: [nix-ref-generated, nix-ref-lib, lib-lists-all, builtins-all, lib-all]
type: reference
status: active
verified: 2026-12-08
---

> lib.lists.all -- Returns true if function `pred` returns true for all elements of `list`.

# lib.lists.all

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:736` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.all`, `lib.all`

noogle: https://noogle.dev/f/lib/lists/all/

Returns true if function `pred` returns true for all elements of
`list`.

# Inputs

`pred`

: Predicate

`list`

: Input list

# Type

```
all :: (a -> Bool) -> [a] -> Bool
```

# Examples
:::{.example}
## `lib.lists.all` usage example

```nix
all (x: x < 3) [ 1 2 ]
=> true
all (x: x < 3) [ 1 2 3 ]
=> false
```

:::

## Related cairns

- [[nix-reference]]
- [[nix-builtin-all]]
