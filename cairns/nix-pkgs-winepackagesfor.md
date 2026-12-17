+++
name = "nix-pkgs-winepackagesfor"
description = "pkgs.winePackagesFor -- winePackagesFor pkgs.winePackagesFor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-winepackagesfor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.winePackagesFor

source: https://noogle.dev/f/pkgs/winePackagesFor/ (fetched 2026-12-08T04:11:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### winePackagesFor

## pkgs.winePackagesFor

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
wineBuild: callPackage ./wine-packages.nix { inherit wineBuild; }

```
