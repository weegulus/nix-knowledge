+++
name = "nix-pkgs-beampackages-beampackages-buildmix"
description = "pkgs.beamPackages.beamPackages.buildMix -- buildMix pkgs.beamPackages.beamPackages.buildMix Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-beampackages-beampackages-buildmix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.beamPackages.beamPackages.buildMix

source: https://noogle.dev/f/pkgs/beamPackages/beamPackages/buildMix/ (fetched 2026-12-08T03:56:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildMix

## pkgs.beamPackages.beamPackages.buildMix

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
