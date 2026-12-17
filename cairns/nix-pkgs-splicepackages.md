+++
name = "nix-pkgs-splicepackages"
description = "pkgs.splicePackages -- splicePackages pkgs.splicePackages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-splicepackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.splicePackages

source: https://noogle.dev/f/pkgs/splicePackages/ (fetched 2026-12-08T04:09:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### splicePackages

## pkgs.splicePackages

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
{
      pkgsBuildBuild,
      pkgsBuildHost,
      pkgsBuildTarget,
      pkgsHostHost,
      pkgsHostTarget,
      pkgsTargetTarget,
    }@args:
    if actuallySplice then spliceReal (renameCrossIndexFrom "pkgs" args) else pkgsHostTarget

```
