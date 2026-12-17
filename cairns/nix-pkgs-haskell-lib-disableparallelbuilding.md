+++
name = "nix-pkgs-haskell-lib-disableparallelbuilding"
description = "pkgs.haskell.lib.disableParallelBuilding -- disableParallelBuilding pkgs.haskell.lib.disableParallelBuilding Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-disableparallelbuilding"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.disableParallelBuilding

source: https://noogle.dev/f/pkgs/haskell/lib/disableParallelBuilding/ (fetched 2026-12-08T04:04:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### disableParallelBuilding

## pkgs.haskell.lib.disableParallelBuilding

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
drv:
    (drv.override (
      args:
      args
      // {
        mkDerivation = drv: (args.mkDerivation drv).override f;
      }
    ))
    // {
      overrideScope = scope: overrideCabal f (drv.overrideScope scope);
    }

```
