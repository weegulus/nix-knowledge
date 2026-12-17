---
source: cairns/nix-lib-kernel-option.md
tags: [nix-ref-generated, nix-ref-lib, lib-kernel-option]
type: reference
status: active
verified: 2026-12-08
---

> lib.kernel.option -- Keeping these around in case we decide to change this horrible implementation :) Noogle detected Implementation The following is the current implementation of this function.

# lib.kernel.option

source: https://noogle.dev/f/lib/kernel/option/ (fetched 2026-12-08T03:37:10Z, noogle's nixpkgs master, not the pin this reference was generated from)

### option

## lib.kernel.option

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Keeping these around in case we decide to change this horrible implementation :)

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
option = x: x // { optional = true; };

```

## Related cairns

- [[nix-reference]]
