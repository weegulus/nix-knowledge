+++
name = "nix-pkgs-releasetools-rpmbuild"
description = "pkgs.releaseTools.rpmBuild -- rpmBuild pkgs.releaseTools.rpmBuild Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-rpmbuild"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.rpmBuild

source: https://noogle.dev/f/pkgs/releaseTools/rpmBuild/ (fetched 2026-12-08T04:08:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

### rpmBuild

## pkgs.releaseTools.rpmBuild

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
args:
    import ./rpm-build.nix (
      {
        inherit lib vmTools;
      }
      // args
    )

```
