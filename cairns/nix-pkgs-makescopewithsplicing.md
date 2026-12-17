+++
name = "nix-pkgs-makescopewithsplicing"
description = "pkgs.makeScopeWithSplicing -- makeScopeWithSplicing pkgs.makeScopeWithSplicing Docs pulled from | This Revision | 16 minutes ago Applied 2 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makescopewithsplicing"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeScopeWithSplicing

source: https://noogle.dev/f/pkgs/makeScopeWithSplicing/ (fetched 2026-12-08T04:06:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeScopeWithSplicing

## pkgs.makeScopeWithSplicing

Docs pulled from | This Revision | 16 minutes ago

###### Applied 2 times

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
otherSplices: keep: extra: f:
    makeScopeWithSplicing' { inherit splicePackages newScope; } {
      inherit
        otherSplices
        keep
        extra
        f
        ;
    }

```
