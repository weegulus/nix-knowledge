+++
name = "nix-pkgs-impureusenativeoptimizations"
description = "pkgs.impureUseNativeOptimizations -- impureUseNativeOptimizations pkgs.impureUseNativeOptimizations Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-impureusenativeoptimizations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.impureUseNativeOptimizations

source: https://noogle.dev/f/pkgs/impureUseNativeOptimizations/ (fetched 2026-12-08T04:05:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

### impureUseNativeOptimizations

## pkgs.impureUseNativeOptimizations

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
stdenv:
    stdenv.override (old: {
      mkDerivationFromStdenv = extendMkDerivationArgs old extension;
    })

```
