+++
name = "nix-pkgs-dotnetcorepackages-combinepackages"
description = "pkgs.dotnetCorePackages.combinePackages -- combinePackages pkgs.dotnetCorePackages.combinePackages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dotnetcorepackages-combinepackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dotnetCorePackages.combinePackages

source: https://noogle.dev/f/pkgs/dotnetCorePackages/combinePackages/ (fetched 2026-12-08T04:00:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

### combinePackages

## pkgs.dotnetCorePackages.combinePackages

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
attrs: callPackage (import ./combine-packages.nix attrs) { }

```
