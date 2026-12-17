+++
name = "nix-pkgs-appendoverlays"
description = "pkgs.appendOverlays -- in one go when calling Nixpkgs, for performance and simplicity."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appendoverlays"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appendOverlays

source: https://noogle.dev/f/pkgs/appendOverlays/ (fetched 2026-12-08T03:55:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

### appendOverlays

## pkgs.appendOverlays

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

in one go when calling Nixpkgs, for performance and simplicity.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
appendOverlays =
      extraOverlays:
      if extraOverlays == [ ] then
        self.__splicedPackages
      else
        nixpkgsFun { overlays = args.overlays ++ extraOverlays; };

```
