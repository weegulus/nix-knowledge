+++
name = "nix-pkgs-releasetools-mvnbuild"
description = "pkgs.releaseTools.mvnBuild -- mvnBuild pkgs.releaseTools.mvnBuild Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-mvnbuild"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.mvnBuild

source: https://noogle.dev/f/pkgs/releaseTools/mvnBuild/ (fetched 2026-12-08T04:08:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mvnBuild

## pkgs.releaseTools.mvnBuild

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
    import ./maven-build.nix (
      {
        inherit lib stdenv;
      }
      // args
    )

```
