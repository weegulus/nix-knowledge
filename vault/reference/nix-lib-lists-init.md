---
source: cairns/nix-lib-lists-init.md
tags: [nix-ref-generated, nix-ref-lib, lib-lists-init, lib-init]
type: reference
status: active
verified: 2026-12-08
---

> lib.lists.init -- Returns all elements but the last.

# lib.lists.init

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1924` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.init`

noogle: https://noogle.dev/f/lib/lists/init/

Returns all elements but the last.

This function throws an error if the list is empty.

# Inputs

`list`

: 1\. Function argument

# Type

```
init :: [a] -> [a]
```

# Examples
:::{.example}
## `lib.lists.init` usage example

```nix
init [ 1 2 3 ]
=> [ 1 2 ]
```

:::

## Related cairns

- [[nix-reference]]
