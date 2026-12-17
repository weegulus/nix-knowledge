---
source: cairns/nix-pkgs-aggregatemodules.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-aggregatemodules]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.aggregateModules -- aggregateModules pkgs.aggregateModules Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!

# pkgs.aggregateModules

source: https://noogle.dev/f/pkgs/aggregateModules/ (fetched 2026-12-08T03:55:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### aggregateModules

## pkgs.aggregateModules

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
modules:
    callPackage ../os-specific/linux/kmod/aggregator.nix {
      inherit (buildPackages) kmod;
      inherit modules;
    }

```

## Related cairns

- [[nix-reference]]
