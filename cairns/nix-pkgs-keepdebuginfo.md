+++
name = "nix-pkgs-keepdebuginfo"
description = "pkgs.keepDebugInfo -- keepDebugInfo pkgs.keepDebugInfo Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-keepdebuginfo"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.keepDebugInfo

source: https://noogle.dev/f/pkgs/keepDebugInfo/ (fetched 2026-12-08T04:05:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### keepDebugInfo

## pkgs.keepDebugInfo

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
