+++
name = "nix-pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage"
description = "pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage -- buildRustPackage pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with yo..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/rustPlatform/buildRustPackage/ (fetched 2026-12-08T04:08:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildRustPackage

## pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage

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
