+++
name = "nix-pkgs-nixosoptionsdoc"
description = "pkgs.nixosOptionsDoc -- nixosOptionsDoc pkgs.nixosOptionsDoc Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-nixosoptionsdoc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.nixosOptionsDoc

source: https://noogle.dev/f/pkgs/nixosOptionsDoc/ (fetched 2026-12-08T04:07:00Z, noogle's nixpkgs master, not the pin this reference was generated from)

### nixosOptionsDoc

## pkgs.nixosOptionsDoc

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
attrs:
    (import ../../nixos/lib/make-options-doc) (
      {
        pkgs = pkgs.__splicedPackages;
        inherit lib;
      }
      // attrs
    )

```
