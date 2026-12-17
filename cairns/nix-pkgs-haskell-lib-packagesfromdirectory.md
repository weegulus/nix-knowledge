+++
name = "nix-pkgs-haskell-lib-packagesfromdirectory"
description = "pkgs.haskell.lib.packagesFromDirectory -- packagesFromDirectory : { directory : Directory, ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-packagesfromdirectory"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.packagesFromDirectory

source: https://noogle.dev/f/pkgs/haskell/lib/packagesFromDirectory/ (fetched 2026-12-08T04:05:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### packagesFromDirectory

## pkgs.haskell.lib.packagesFromDirectory

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

packagesFromDirectory : { directory : Directory, ... } -> HaskellPackageOverrideSet

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
packagesFromDirectory =
    { directory, ... }:

    self: super:
    let
      haskellPaths = lib.filter (lib.hasSuffix ".nix") (builtins.attrNames (builtins.readDir directory));

      toKeyVal = file: {
        name = builtins.replaceStrings [ ".nix" ] [ "" ] file;

        value = self.callPackage (directory + "/${file}") { };
      };

    in
    builtins.listToAttrs (map toKeyVal haskellPaths);

```
