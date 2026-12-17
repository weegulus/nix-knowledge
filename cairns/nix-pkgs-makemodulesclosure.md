+++
name = "nix-pkgs-makemodulesclosure"
description = "pkgs.makeModulesClosure -- makeModulesClosure pkgs.makeModulesClosure Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makemodulesclosure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeModulesClosure

source: https://noogle.dev/f/pkgs/makeModulesClosure/ (fetched 2026-12-08T04:06:17Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeModulesClosure

## pkgs.makeModulesClosure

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
      kernel,
      firmware,
      rootModules,
      allowMissing ? false,
      extraFirmwarePaths ? [ ],
    }:
    callPackage ../build-support/kernel/modules-closure.nix {
      inherit
        kernel
        firmware
        rootModules
        allowMissing
        extraFirmwarePaths
        ;
    }

```
