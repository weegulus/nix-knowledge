+++
name = "nix-pkgs-releasetools-coverityanalysis"
description = "pkgs.releaseTools.coverityAnalysis -- coverityAnalysis pkgs.releaseTools.coverityAnalysis Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-coverityanalysis"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.coverityAnalysis

source: https://noogle.dev/f/pkgs/releaseTools/coverityAnalysis/ (fetched 2026-12-08T04:08:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

### coverityAnalysis

## pkgs.releaseTools.coverityAnalysis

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
    nixBuild (
      {
        inherit cov-build xz;
        doCoverityAnalysis = true;
      }
      // args
    )

```
