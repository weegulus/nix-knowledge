+++
name = "nix-pkgs-python3packages-disabledif"
description = "pkgs.python3Packages.disabledIf -- disabledIf pkgs.python3Packages.disabledIf Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-disabledif"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.disabledIf

source: https://noogle.dev/f/pkgs/python3Packages/disabledIf/ (fetched 2026-12-08T04:07:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### disabledIf

## pkgs.python3Packages.disabledIf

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
x: drv: if x then disabled drv else drv

```
