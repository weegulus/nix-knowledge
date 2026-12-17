+++
name = "nix-pkgs-agdapackages-withpackages"
description = "pkgs.agdaPackages.withPackages -- withPackages pkgs.agdaPackages.withPackages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-agdapackages-withpackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.agdaPackages.withPackages

source: https://noogle.dev/f/pkgs/agdaPackages/withPackages/ (fetched 2026-12-08T03:55:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

### withPackages

## pkgs.agdaPackages.withPackages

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
arg: if isAttrs arg then withPackages' arg else withPackages' { pkgs = arg; }

```
