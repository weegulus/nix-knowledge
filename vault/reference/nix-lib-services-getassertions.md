---
source: cairns/nix-lib-services-getassertions.md
tags: [nix-ref-generated, nix-ref-lib, lib-services-getassertions]
type: reference
status: active
verified: 2026-12-08
---

> lib.services.getAssertions -- getAssertions lib.services.getAssertions Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!

# lib.services.getAssertions

source: https://noogle.dev/f/lib/services/getAssertions/ (fetched 2026-12-08T03:45:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getAssertions

## lib.services.getAssertions

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
loc: config:
    f loc config
    ++ concatLists (
      mapAttrsToList (
        k: v:
        flattenMapServicesConfigToList f (
          loc
          ++ [
            "services"
            k
          ]
        ) v
      ) config.services
    )

```

## Related cairns

- [[nix-reference]]
