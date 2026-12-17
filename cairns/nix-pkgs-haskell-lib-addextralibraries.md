+++
name = "nix-pkgs-haskell-lib-addextralibraries"
description = "pkgs.haskell.lib.addExtraLibraries -- addExtraLibraries pkgs.haskell.lib.addExtraLibraries Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-addextralibraries"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.addExtraLibraries

source: https://noogle.dev/f/pkgs/haskell/lib/addExtraLibraries/ (fetched 2026-12-08T04:03:57Z, noogle's nixpkgs master, not the pin this reference was generated from)

### addExtraLibraries

## pkgs.haskell.lib.addExtraLibraries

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
drv: xs: compose.addExtraLibraries xs drv

```
