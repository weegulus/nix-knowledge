+++
name = "nix-pkgs-buildgomodule"
description = "pkgs.buildGoModule -- buildGoModule pkgs.buildGoModule Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-buildgomodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.buildGoModule

source: https://noogle.dev/f/pkgs/buildGoModule/ (fetched 2026-12-08T03:58:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildGoModule

## pkgs.buildGoModule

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
