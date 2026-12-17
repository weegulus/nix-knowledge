+++
name = "nix-pkgs-beampackages-beampackages-buildrebar3"
description = "pkgs.beamPackages.beamPackages.buildRebar3 -- buildRebar3 pkgs.beamPackages.beamPackages.buildRebar3 Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-beampackages-beampackages-buildrebar3"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.beamPackages.beamPackages.buildRebar3

source: https://noogle.dev/f/pkgs/beamPackages/beamPackages/buildRebar3/ (fetched 2026-12-08T03:56:41Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildRebar3

## pkgs.beamPackages.beamPackages.buildRebar3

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
