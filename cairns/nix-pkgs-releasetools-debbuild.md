+++
name = "nix-pkgs-releasetools-debbuild"
description = "pkgs.releaseTools.debBuild -- debBuild pkgs.releaseTools.debBuild Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-debbuild"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.debBuild

source: https://noogle.dev/f/pkgs/releaseTools/debBuild/ (fetched 2026-12-08T04:08:10Z, noogle's nixpkgs master, not the pin this reference was generated from)

### debBuild

## pkgs.releaseTools.debBuild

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
    import ./debian-build.nix (
      {
        inherit
          lib
          stdenv
          vmTools
          checkinstall
          ;
      }
      // args
    )

```
