+++
name = "nix-pkgs-buildgo126module"
description = "pkgs.buildGo126Module -- buildGo126Module pkgs.buildGo126Module Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-buildgo126module"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.buildGo126Module

source: https://noogle.dev/f/pkgs/buildGo126Module/ (fetched 2026-12-08T03:58:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildGo126Module

## pkgs.buildGo126Module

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
