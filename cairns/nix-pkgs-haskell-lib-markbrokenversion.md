+++
name = "nix-pkgs-haskell-lib-markbrokenversion"
description = "pkgs.haskell.lib.markBrokenVersion -- markBrokenVersion pkgs.haskell.lib.markBrokenVersion Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-markbrokenversion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.markBrokenVersion

source: https://noogle.dev/f/pkgs/haskell/lib/markBrokenVersion/ (fetched 2026-12-08T04:05:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### markBrokenVersion

## pkgs.haskell.lib.markBrokenVersion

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
version: drv:
    assert drv.version == version;
    markBroken drv

```
