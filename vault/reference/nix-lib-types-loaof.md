---
source: cairns/nix-lib-types-loaof.md
tags: [nix-ref-generated, nix-ref-lib, lib-types-loaof]
type: reference
status: active
verified: 2026-12-08
---

> lib.types.loaOf -- TODO: deprecate this in the future: Noogle detected Implementation The following is the current implementation of this function.

# lib.types.loaOf

source: https://noogle.dev/f/lib/types/loaOf/ (fetched 2026-12-08T03:54:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

### loaOf

## lib.types.loaOf

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

TODO: deprecate this in the future:

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
loaOf =
    elemType:
    lib.types.attrsOf elemType
    // {
      name = "loaOf";
      deprecationMessage =
        "Mixing lists with attribute values is no longer"
        + " possible; please use `types.attrsOf` instead. See"
        + " https://github.com/NixOS/nixpkgs/issues/1800 for the motivation.";
      nestedTypes.elemType = elemType;
    };

```

## Related cairns

- [[nix-reference]]
