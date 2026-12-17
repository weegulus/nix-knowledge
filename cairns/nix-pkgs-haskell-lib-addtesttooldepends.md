+++
name = "nix-pkgs-haskell-lib-addtesttooldepends"
description = "pkgs.haskell.lib.addTestToolDepends -- addTestToolDepends pkgs.haskell.lib.addTestToolDepends Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-addtesttooldepends"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.addTestToolDepends

source: https://noogle.dev/f/pkgs/haskell/lib/addTestToolDepends/ (fetched 2026-12-08T04:04:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

### addTestToolDepends

## pkgs.haskell.lib.addTestToolDepends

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
drv: xs: compose.addTestToolDepends xs drv

```
