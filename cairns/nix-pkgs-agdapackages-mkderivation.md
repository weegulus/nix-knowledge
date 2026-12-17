+++
name = "nix-pkgs-agdapackages-mkderivation"
description = "pkgs.agdaPackages.mkDerivation -- mkDerivation pkgs.agdaPackages.mkDerivation Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-agdapackages-mkderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.agdaPackages.mkDerivation

source: https://noogle.dev/f/pkgs/agdaPackages/mkDerivation/ (fetched 2026-12-08T03:55:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkDerivation

## pkgs.agdaPackages.mkDerivation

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
args: stdenv.mkDerivation (args // defaults args)

```
