+++
name = "nix-pkgs-buildgraalvmnativeimage"
description = "pkgs.buildGraalvmNativeImage -- buildGraalvmNativeImage pkgs.buildGraalvmNativeImage Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-buildgraalvmnativeimage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.buildGraalvmNativeImage

source: https://noogle.dev/f/pkgs/buildGraalvmNativeImage/ (fetched 2026-12-08T03:58:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildGraalvmNativeImage

## pkgs.buildGraalvmNativeImage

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
