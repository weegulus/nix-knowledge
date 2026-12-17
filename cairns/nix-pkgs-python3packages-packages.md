+++
name = "nix-pkgs-python3packages-packages"
description = "pkgs.python3Packages.packages -- packages pkgs.python3Packages.packages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-packages", "pkgs-dhallpackages-unfix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.packages

source: https://noogle.dev/f/pkgs/python3Packages/packages/ (fetched 2026-12-08T04:07:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.dhallPackages.__unfix__`

### packages

## pkgs.python3Packages.packages

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.dhallPackages.__unfix__

### Implementation

The following is the current implementation of this function.

```
final:
      let
        prev = f final;
      in
      prev // overlay final prev

```
