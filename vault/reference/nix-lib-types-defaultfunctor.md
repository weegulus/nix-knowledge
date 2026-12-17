---
source: cairns/nix-lib-types-defaultfunctor.md
tags: [nix-ref-generated, nix-ref-lib, lib-types-defaultfunctor, lib-defaultfunctor]
type: reference
status: active
verified: 2026-12-08
---

> lib.types.defaultFunctor -- Default type functor Noogle detected Aliases - lib.defaultFunctor Implementation The following is the current implementation of this function.

# lib.types.defaultFunctor

source: https://noogle.dev/f/lib/types/defaultFunctor/ (fetched 2026-12-08T03:54:10Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.defaultFunctor`

### defaultFunctor

## lib.types.defaultFunctor

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Default type functor

##### Noogle detected

### Aliases

- lib.defaultFunctor

### Implementation

The following is the current implementation of this function.

```
defaultFunctor = name: {
    inherit name;
    type = lib.types.${name} or null;
    payload = null;
    binOp = a: b: null;
  };

```

## Related cairns

- [[nix-reference]]
