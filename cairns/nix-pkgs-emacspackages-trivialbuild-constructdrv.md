+++
name = "nix-pkgs-emacspackages-trivialbuild-constructdrv"
description = "pkgs.emacsPackages.trivialBuild.constructDrv -- constructDrv pkgs.emacsPackages.trivialBuild.constructDrv Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackages-trivialbuild-constructdrv"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackages.trivialBuild.constructDrv

source: https://noogle.dev/f/pkgs/emacsPackages/trivialBuild/constructDrv/ (fetched 2026-12-08T04:02:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

### constructDrv

## pkgs.emacsPackages.trivialBuild.constructDrv

Functor

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
fpargs:
        transformDrv (
          constructDrv (
            final:
            let
              previous = if isFunction fpargs then fpargs final else fpargs;
            in
            removeAttrs previous excludeDrvArgNames // extendDrvArgs final previous
          )
        )

```
