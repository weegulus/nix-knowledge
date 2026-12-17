+++
name = "nix-pkgs-releasetools-clanganalysis"
description = "pkgs.releaseTools.clangAnalysis -- clangAnalysis pkgs.releaseTools.clangAnalysis Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-clanganalysis"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.clangAnalysis

source: https://noogle.dev/f/pkgs/releaseTools/clangAnalysis/ (fetched 2026-12-08T04:08:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

### clangAnalysis

## pkgs.releaseTools.clangAnalysis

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
        inherit clang-analyzer;
        doClangAnalysis = true;
      }
      // args
    )

```
