---
source: cairns/nix-lib-trivial-flip.md
tags: [nix-ref-generated, nix-ref-lib, lib-trivial-flip, lib-flip]
type: reference
status: active
verified: 2026-12-08
---

> lib.trivial.flip -- Flip the order of the arguments of a binary function.

# lib.trivial.flip

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:376` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.flip`

noogle: https://noogle.dev/f/lib/trivial/flip/

Flip the order of the arguments of a binary function.

# Inputs

`f`

: 1\. Function argument

`a`

: 2\. Function argument

`b`

: 3\. Function argument

# Type

```
flip :: (a -> b -> c) -> (b -> a -> c)
```

# Examples
:::{.example}
## `lib.trivial.flip` usage example

```nix
flip concat [1] [2]
=> [ 2 1 ]
```

:::

## Related cairns

- [[nix-reference]]
