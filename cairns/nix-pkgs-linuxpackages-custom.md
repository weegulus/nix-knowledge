+++
name = "nix-pkgs-linuxpackages-custom"
description = "pkgs.linuxPackages_custom -- linuxPackages_custom pkgs.linuxPackages_custom Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-linuxpackages-custom"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.linuxPackages_custom

source: https://noogle.dev/f/pkgs/linuxPackages_custom/ (fetched 2026-12-08T04:06:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### linuxPackages_custom

## pkgs.linuxPackages_custom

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
{
      version,
      src,
      modDirVersion ? lib.versions.pad 3 version,
      configfile,
      allowImportFromDerivation ? false,
    }:
    recurseIntoAttrs (
      packagesFor (manualConfig {
        inherit
          version
          src
          modDirVersion
          configfile
          allowImportFromDerivation
          ;
      })
    )

```
