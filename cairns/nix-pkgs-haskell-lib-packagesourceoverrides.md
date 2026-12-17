+++
name = "nix-pkgs-haskell-lib-packagesourceoverrides"
description = "pkgs.haskell.lib.packageSourceOverrides -- the packages named in the input set to the corresponding versions Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-packagesourceoverrides"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.packageSourceOverrides

source: https://noogle.dev/f/pkgs/haskell/lib/packageSourceOverrides/ (fetched 2026-12-08T04:05:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### packageSourceOverrides

## pkgs.haskell.lib.packageSourceOverrides

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

the packages named in the input set to the corresponding versions

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
packageSourceOverrides =
    overrides: self: super:
    pkgs.lib.mapAttrs (
      name: src:
      let
        isPath = x: builtins.substring 0 1 (toString x) == "/";
        generateExprs = if isPath src then self.callCabal2nix else self.callHackage;
      in
      generateExprs name src { }
    ) overrides;

```
